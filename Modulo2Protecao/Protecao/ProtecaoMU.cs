using System;
using Modulo2Protecao.Configuracao;
using Modulo2Protecao.Rede;

namespace Modulo2Protecao.Protecao
{
    public enum EstadoProtecao
    {
        Vigilancia,   // E1: I < Ip51
        Pickup,       // E2: Ip51 < I < Ip50, acumulador subindo
        Trip,         // E3: trip enviado, esperando a corrente normalizar
        Arrefecimento // E4: I < Ip51 com acumulador > 0, descendo
    }

    /// <summary>O que a thread deve fazer depois de processar uma medição.</summary>
    public class AcaoProtecao
    {
        public bool enviarInicio;   // 102/1 INICIO + 100/10
        public bool enviarFim;      // 102/1 FIM
        public string tipoFalha;    // "ANSI_50" ou "ANSI_51"
        public string fase;
        public double corrente;
    }

    /// <summary>
    /// Máquina de estados das funções 50 e 51 de UMA MU (Seção 3.2 do relatório).
    /// Não usa rede nem threads: recebe medições e devolve ações. Assim dá para testar sozinha.
    /// </summary>
    public class ProtecaoMU
    {
        public EstadoProtecao Estado { get; private set; } = EstadoProtecao.Vigilancia;

        /// <summary>Acumulador da F51: 0 = nada, 1 = trip.</summary>
        public double Acumulador { get; private set; }

        public string TipoFalhaAtiva { get; private set; }

        /// <summary>Fase que causou o trip; o FIM repete essa fase para casar com o INICIO.</summary>
        public string FaseAtiva { get; private set; }

        private double ultimoMs = double.NaN;

        /// <summary>delta_t máximo aceito entre pacotes (evita salto após perda de pacotes).</summary>
        private const double DeltaMaxMs = 1000.0;

        public AcaoProtecao Processar(Medicao m, ParametrosProtecao p)
        {
            double dtMs = double.IsNaN(ultimoMs) ? 0 : Math.Min(Math.Max(m.recebidoMs - ultimoMs, 0), DeltaMaxMs);
            ultimoMs = m.recebidoMs;

            double imax = m.Imax(out string fase);
            var acao = new AcaoProtecao { fase = fase, corrente = imax };

            if (Estado == EstadoProtecao.Trip)
            {
                // Fim do evento: corrente voltou abaixo do pickup da F51 (RF08).
                if (imax < p.pickup51)
                {
                    acao.enviarFim = true;
                    acao.tipoFalha = TipoFalhaAtiva;
                    acao.fase = FaseAtiva; // a fase de maior corrente agora é aleatória (todas ~nominais)
                    Resetar();
                }
                return acao;
            }

            // ANSI 50: instantânea.
            if (imax >= p.pickup50)
                return Disparar(acao, "ANSI_50");

            if (imax > p.pickup51)
            {
                // ANSI 51: integra 1/t(I) a cada pacote.
                double tTrip = CurvasIEC.TempoTripSegundos(imax, p.pickup51, p.dial, p.curva);
                if (!double.IsInfinity(tTrip))
                    Acumulador += (dtMs / 1000.0) / tTrip;
                Estado = EstadoProtecao.Pickup;
                if (Acumulador >= 1.0)
                    return Disparar(acao, "ANSI_51");
            }
            else if (Acumulador > 0)
            {
                // Arrefecimento linear: de 100% a 0% em tempoResetMs.
                double taxa = p.tempoResetMs > 0 ? dtMs / p.tempoResetMs : 1.0;
                Acumulador = Math.Max(0, Acumulador - taxa);
                Estado = Acumulador > 0 ? EstadoProtecao.Arrefecimento : EstadoProtecao.Vigilancia;
            }
            else
            {
                Estado = EstadoProtecao.Vigilancia;
            }
            return acao;
        }

        private AcaoProtecao Disparar(AcaoProtecao acao, string tipo)
        {
            Estado = EstadoProtecao.Trip;
            TipoFalhaAtiva = tipo;
            FaseAtiva = acao.fase;
            Acumulador = 1.0;
            acao.enviarInicio = true;
            acao.tipoFalha = tipo;
            return acao;
        }

        private void Resetar()
        {
            Estado = EstadoProtecao.Vigilancia;
            Acumulador = 0;
            TipoFalhaAtiva = null;
            FaseAtiva = null;
        }
    }
}
