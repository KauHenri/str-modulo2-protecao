using System;
using System.Net;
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

        public ComunicacaoUdp(int porta)
        {
            Porta = porta;
            udp = new UdpClient();
            // Permite rodar junto com outros módulos na mesma máquina e porta.
            udp.Client.SetSocketOption(SocketOptionLevel.Socket, SocketOptionName.ReuseAddress, true);
            udp.Client.ReceiveBufferSize = 1 << 20; // absorve rajadas de 99/2
            udp.EnableBroadcast = true;
            udp.Client.Bind(new IPEndPoint(IPAddress.Any, porta));
            destinoBroadcast = new IPEndPoint(IPAddress.Broadcast, porta);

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
