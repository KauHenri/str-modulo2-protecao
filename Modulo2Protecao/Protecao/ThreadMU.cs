using System;
using System.Collections.Concurrent;
using System.Threading;
using Modulo2Protecao.Configuracao;
using Modulo2Protecao.Rede;
using Modulo2Protecao.Util;

namespace Modulo2Protecao.Protecao
{
    /// <summary>Foto do estado de uma MU para a tela (cópia, sem travar a thread).</summary>
    public class ResumoMU
    {
        public int idMU;
        public EstadoProtecao estado;
        public double Ia, Ib, Ic, acumulador;
        public long pacotes, perdidos, descartadosFila;
        public double ultimoPacoteMs, ultimaLatenciaTripMs;
        public string ultimaUri;
    }

    /// <summary>
    /// Thread dedicada de uma MU (RF02 / requisito 3 do professor).
    /// Recebe medições por uma fila própria e roda a ProtecaoMU.
    /// </summary>
    public class ThreadMU
    {
        public int IdMU { get; }

        private readonly BlockingCollection<Medicao> fila =
            new BlockingCollection<Medicao>(new ConcurrentQueue<Medicao>(), 10000);
        private readonly Thread thread;
        private readonly ConfigMUs config;
        private readonly ComunicacaoUdp rede;
        private readonly ProtecaoMU protecao = new ProtecaoMU();

        private readonly object travaResumo = new object();
        private readonly ResumoMU resumo;
        private long ultimoNumPct = -1;

        /// <summary>Lido pelo watchdog sem trava (double de 64 bits: usar Volatile/Interlocked).</summary>
        private long ultimoPacoteMsBits;
        public double UltimoPacoteMs => BitConverter.Int64BitsToDouble(Interlocked.Read(ref ultimoPacoteMsBits));

        public ThreadMU(int idMU, ConfigMUs config, ComunicacaoUdp rede)
        {
            IdMU = idMU;
            this.config = config;
            this.rede = rede;
            resumo = new ResumoMU { idMU = idMU };
            MarcarChegada(Relogio.AgoraMs);

            thread = new Thread(Loop)
            {
                IsBackground = true,
                Name = "MU " + idMU,
                Priority = ThreadPriority.AboveNormal
            };
            thread.Start();
            Log.Info($"MU {idMU} detectada. Thread criada.");
        }

        private void MarcarChegada(double ms) =>
            Interlocked.Exchange(ref ultimoPacoteMsBits, BitConverter.DoubleToInt64Bits(ms));

        /// <summary>Chamado pela thread receptora. Nunca bloqueia.</summary>
        public void Enfileirar(Medicao m)
        {
            MarcarChegada(m.recebidoMs);
            try
            {
                if (!fila.TryAdd(m))
                    lock (travaResumo) resumo.descartadosFila++;
            }
            catch (InvalidOperationException) { }  // thread já finalizada pelo watchdog (inclui ObjectDisposed)
        }

        private void Loop()
        {
            try
            {
                foreach (Medicao m in fila.GetConsumingEnumerable())
                    Processar(m);
            }
            catch (Exception ex)
            {
                Log.Info($"MU {IdMU}: erro na thread: {ex.Message}");
            }
        }

        private void Processar(Medicao m)
        {
            ParametrosProtecao p = config.Obter(IdMU);
            AcaoProtecao acao = protecao.Processar(m, p);

            if (acao.enviarInicio)
            {
                rede.EnviarBroadcast(Pacotes.Evento102(IdMU, acao.tipoFalha, true, acao.fase, acao.corrente));
                double latencia = Relogio.AgoraMs - m.recebidoMs; // RTR01: recepção -> envio
                rede.EnviarBroadcast(Pacotes.Controle100_10(IdMU));
                lock (travaResumo) resumo.ultimaLatenciaTripMs = latencia;
                Log.Info($"MU {IdMU}: TRIP {acao.tipoFalha} fase {acao.fase} I={acao.corrente:F2} A. " +
                         $"102/1 INICIO e 100/10 enviados. Latência {latencia:F3} ms.");
            }
            else if (acao.enviarFim)
            {
                rede.EnviarBroadcast(Pacotes.Evento102(IdMU, acao.tipoFalha, false, acao.fase, acao.corrente));
                Log.Info($"MU {IdMU}: corrente normalizada ({acao.corrente:F2} A). 102/1 FIM enviado.");
            }

            lock (travaResumo)
            {
                resumo.estado = protecao.Estado;
                resumo.acumulador = protecao.Acumulador;
                resumo.Ia = m.Ia; resumo.Ib = m.Ib; resumo.Ic = m.Ic;
                resumo.pacotes++;
                resumo.ultimaUri = m.uri == "" ? "(mockup)" : m.uri;
                resumo.ultimoPacoteMs = m.recebidoMs;
                if (ultimoNumPct >= 0 && m.numPct > ultimoNumPct + 1)
                    resumo.perdidos += m.numPct - ultimoNumPct - 1;
                ultimoNumPct = m.numPct;
            }
        }

        public ResumoMU Resumo()
        {
            lock (travaResumo) return (ResumoMU)resumo.MemberwiseCloneCopy();
        }

        /// <summary>
        /// Finaliza a thread (RF07). Se a MU sumiu com trip ativo, envia o FIM para
        /// os Módulos 3 e 4 não ficarem com o evento aberto para sempre.
        /// </summary>
        public void Finalizar()
        {
            fila.CompleteAdding();              // "sentinela": o foreach termina
            thread.Join(2000);
            if (protecao.Estado == EstadoProtecao.Trip)
            {
                rede.EnviarBroadcast(Pacotes.Evento102(IdMU, protecao.TipoFalhaAtiva, false, protecao.FaseAtiva, 0));
                Log.Info($"MU {IdMU}: desconectou durante o trip. 102/1 FIM enviado.");
            }
            fila.Dispose();
        }
    }

    internal static class ResumoExt
    {
        public static ResumoMU MemberwiseCloneCopy(this ResumoMU r) => new ResumoMU
        {
            idMU = r.idMU, estado = r.estado, Ia = r.Ia, Ib = r.Ib, Ic = r.Ic,
            acumulador = r.acumulador, pacotes = r.pacotes, perdidos = r.perdidos,
            descartadosFila = r.descartadosFila, ultimoPacoteMs = r.ultimoPacoteMs,
            ultimaLatenciaTripMs = r.ultimaLatenciaTripMs, ultimaUri = r.ultimaUri
        };
    }
}
