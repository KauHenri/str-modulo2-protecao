using System;
using System.Linq;
using System.Net;
using System.Net.NetworkInformation;
using System.Net.Sockets;
using System.Text;
using System.Threading;
using Modulo2Protecao.Util;

namespace Modulo2Protecao.Rede
{
    /// <summary>
    /// Socket UDP do Módulo 2: uma thread receptora (bloqueante) e envio em broadcast.
    /// A thread receptora só lê o datagrama e chama o despachante; não faz cálculo.
    /// </summary>
    public class ComunicacaoUdp : IDisposable
    {
        private readonly UdpClient udp;
        private readonly IPEndPoint destinoBroadcast;
        private readonly object travaEnvio = new object();
        private readonly Thread threadRecepcao;
        private volatile bool rodando = true;

        /// <summary>Chamado para cada datagrama: (texto, instante de chegada em ms).</summary>
        public event Action<string, double> DatagramaRecebido;

        public int Porta { get; }

        /// <summary>Para onde vão os envios, ex.: "10.10.127.255 (Wi-Fi)". Mostrado no log.</summary>
        public string DescricaoDestino { get; }

        /// <param name="broadcastManual">Endereço fixo de broadcast; vazio = escolher automaticamente.</param>
        public ComunicacaoUdp(int porta, string broadcastManual = null)
        {
            Porta = porta;
            udp = new UdpClient();
            // Permite rodar junto com outros módulos na mesma máquina e porta.
            udp.Client.SetSocketOption(SocketOptionLevel.Socket, SocketOptionName.ReuseAddress, true);
            udp.Client.ReceiveBufferSize = 1 << 20; // absorve rajadas de 99/2
            udp.EnableBroadcast = true;
            udp.Client.Bind(new IPEndPoint(IPAddress.Any, porta));
            IPAddress destino = EscolherBroadcast(broadcastManual, out string descricao);
            destinoBroadcast = new IPEndPoint(destino, porta);
            DescricaoDestino = descricao;

            threadRecepcao = new Thread(LoopRecepcao)
            {
                IsBackground = true,
                Name = "Recepcao UDP",
                Priority = ThreadPriority.AboveNormal
            };
            threadRecepcao.Start();
        }

        private void LoopRecepcao()
        {
            IPEndPoint origem = new IPEndPoint(IPAddress.Any, 0);
            while (rodando)
            {
                try
                {
                    byte[] dados = udp.Receive(ref origem);
                    double agora = Relogio.AgoraMs;
                    DatagramaRecebido?.Invoke(Encoding.UTF8.GetString(dados), agora);
                }
                catch (SocketException) when (!rodando) { return; }
                catch (ObjectDisposedException) { return; }
                catch (Exception ex)
                {
                    Log.Info("Erro na recepção UDP: " + ex.Message);
                }
            }
        }

        /// <summary>
        /// Escolhe o endereço de broadcast da rede física (ex.: 10.10.127.255 numa /17).
        /// O 255.255.255.255 sai pela interface de menor métrica, que pode ser uma VPN
        /// (Radmin, Hamachi...): aí os outros módulos não recebem o 102/1. O broadcast da
        /// sub-rede é roteado pela interface certa e chega igual a quem escuta em 0.0.0.0.
        /// </summary>
        private static IPAddress EscolherBroadcast(string manual, out string descricao)
        {
            if (!string.IsNullOrWhiteSpace(manual))
            {
                if (IPAddress.TryParse(manual.Trim(), out IPAddress fixo) && fixo.AddressFamily == AddressFamily.InterNetwork)
                {
                    descricao = fixo + " (fixo no config_mus.json)";
                    return fixo;
                }
                Log.Info($"enderecoBroadcast inválido no config_mus.json: \"{manual}\". Usando escolha automática.");
            }

            IPAddress melhor = null;
            int melhorPrioridade = int.MaxValue;
            descricao = null;
            int candidatas = 0;

            foreach (NetworkInterface ni in NetworkInterface.GetAllNetworkInterfaces())
            {
                if (ni.OperationalStatus != OperationalStatus.Up) continue;
                if (ni.NetworkInterfaceType == NetworkInterfaceType.Loopback ||
                    ni.NetworkInterfaceType == NetworkInterfaceType.Tunnel) continue;
                string nome = (ni.Name + " " + ni.Description).ToLowerInvariant();
                if (PalavrasVirtuais.Any(nome.Contains)) continue;

                IPInterfaceProperties props = ni.GetIPProperties();
                bool temGateway = props.GatewayAddresses.Any(g =>
                    g.Address.AddressFamily == AddressFamily.InterNetwork && !g.Address.Equals(IPAddress.Any));

                foreach (UnicastIPAddressInformation ua in props.UnicastAddresses)
                {
                    if (ua.Address.AddressFamily != AddressFamily.InterNetwork || ua.IPv4Mask == null) continue;
                    byte[] ip = ua.Address.GetAddressBytes();
                    byte[] mascara = ua.IPv4Mask.GetAddressBytes();
                    if (ip[0] == 169 && ip[1] == 254) continue;               // sem DHCP
                    uint m = BitConverter.ToUInt32(mascara, 0);
                    if (m == 0 || m == uint.MaxValue) continue;               // máscara inválida ou /32

                    byte[] bc = new byte[4];
                    for (int i = 0; i < 4; i++) bc[i] = (byte)(ip[i] | ~mascara[i]);

                    // Prioridade: com gateway antes de sem gateway; cabo antes de Wi-Fi.
                    int prioridade = (temGateway ? 0 : 10) +
                                     (ni.NetworkInterfaceType == NetworkInterfaceType.Ethernet ? 0 : 1);
                    candidatas++;
                    if (prioridade < melhorPrioridade)
                    {
                        melhorPrioridade = prioridade;
                        melhor = new IPAddress(bc);
                        descricao = $"{melhor} ({ni.Name}, IP {ua.Address})";
                    }
                }
            }

            if (melhor == null)
            {
                descricao = "255.255.255.255 (nenhuma rede física encontrada; confira VPNs ligadas)";
                return IPAddress.Broadcast;
            }
            if (candidatas > 1)
                descricao += $" – {candidatas} redes físicas ativas; se for a errada, fixe enderecoBroadcast no config_mus.json";
            return melhor;
        }

        private static readonly string[] PalavrasVirtuais =
        {
            "vpn", "radmin", "hamachi", "zerotier", "tailscale", "wireguard", "openvpn", "tap-windows",
            "virtual", "vethernet", "hyper-v", "vmware", "virtualbox", "loopback", "bluetooth"
        };

        public void EnviarBroadcast(string json)
        {
            byte[] bytes = Encoding.UTF8.GetBytes(json);
            lock (travaEnvio)
            {
                try { udp.Send(bytes, bytes.Length, destinoBroadcast); }
                catch (Exception ex) { Log.Info("Erro no envio UDP: " + ex.Message); }
            }
        }

        public void Dispose()
        {
            rodando = false;
            udp.Close();
            threadRecepcao.Join(1000);
        }
    }
}
