using System;
using System.Collections.Concurrent;
using System.Collections.Generic;
using System.Linq;
using System.Threading;
using Modulo2Protecao.Configuracao;
using Modulo2Protecao.Rede;
using Modulo2Protecao.Util;

namespace Modulo2Protecao.Protecao
{
    /// <summary>
    /// Despachante + watchdog (Seção 3.1 do relatório):
    ///  - cada medição vai para a fila da sua MU; MU nova ganha thread nova (RF02);
    ///  - a cada 500 ms o watchdog encerra as MUs sem pacote há mais de 3 s (RF07).
    /// </summary>
    public class GerenciadorMUs : IDisposable
    {
        private readonly ConcurrentDictionary<int, ThreadMU> mus = new ConcurrentDictionary<int, ThreadMU>();
        private readonly ConfigMUs config;
        private readonly ComunicacaoUdp rede;
        private readonly Thread watchdog;
        private volatile bool rodando = true;
        private readonly object travaCriacao = new object();

        public long Invalidos;   // JSON inválido (RR01)
        public long Ignorados;   // URIs de outros módulos (RI02)

        public GerenciadorMUs(ConfigMUs config, ComunicacaoUdp rede)
        {
            this.config = config;
            this.rede = rede;
            Pacotes.Aquecer();
            rede.DatagramaRecebido += AoReceber;
            watchdog = new Thread(LoopWatchdog) { IsBackground = true, Name = "Watchdog" };
            watchdog.Start();
        }

        private void AoReceber(string texto, double recebidoMs)
        {
            switch (ParserMedicao.TentarLer(texto, recebidoMs, out Medicao m))
            {
                case ParserMedicao.Resultado.Invalido:
                    Interlocked.Increment(ref Invalidos);
                    return;
                case ParserMedicao.Resultado.Ignorado:
                    Interlocked.Increment(ref Ignorados);
                    return;
            }

            if (!mus.TryGetValue(m.idMU, out ThreadMU t))
            {
                lock (travaCriacao)
                {
                    if (!rodando) return;
                    t = mus.GetOrAdd(m.idMU, id => new ThreadMU(id, config, rede));
                }
            }
            t.Enfileirar(m);
        }

        private void LoopWatchdog()
        {
            while (rodando)
            {
                Thread.Sleep(500);
                double agora = Relogio.AgoraMs;
                foreach (var par in mus.ToArray())
                {
                    if (agora - par.Value.UltimoPacoteMs > config.timeoutWatchdogMs
                        && mus.TryRemove(par.Key, out ThreadMU t))
                    {
                        t.Finalizar();
                        Log.Info($"MU {par.Key} desconectada por inatividade. Thread finalizada.");
                    }
                }
            }
        }

        public List<ResumoMU> Resumos() =>
            mus.Values.Select(t => t.Resumo()).OrderBy(r => r.idMU).ToList();

        public void Dispose()
        {
            rodando = false;
            rede.DatagramaRecebido -= AoReceber;
            watchdog.Join(1000);
            lock (travaCriacao)
            {
                foreach (int id in mus.Keys.ToArray())
                    if (mus.TryRemove(id, out ThreadMU t)) t.Finalizar();
            }
        }
    }
}
