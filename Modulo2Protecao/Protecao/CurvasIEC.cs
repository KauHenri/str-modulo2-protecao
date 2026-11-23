using System;
using Modulo2Protecao.Configuracao;

namespace Modulo2Protecao.Protecao
{
    /// <summary>
    /// Curvas de tempo inverso da IEC 60255-151:  t = TD * k / ((I/Ip)^alfa - 1)
    /// Ex.: Normal Inversa, Ip = 15 A, TD = 0,5, I = 25 A  ->  t ≈ 6,81 s.
    /// </summary>
    public static class CurvasIEC
    {
        public static void Constantes(TipoCurva curva, out double k, out double alfa)
        {
            switch (curva)
            {
                case TipoCurva.MuitoInversa: k = 13.5; alfa = 1.0; break;
                case TipoCurva.ExtremamenteInversa: k = 80.0; alfa = 2.0; break;
                default: k = 0.14; alfa = 0.02; break;
            }
        }

        /// <summary>Tempo de trip em segundos. Infinito se I &lt;= Ip.</summary>
        public static double TempoTripSegundos(double corrente, double pickup, double dial, TipoCurva curva)
        {
            if (pickup <= 0 || corrente <= pickup) return double.PositiveInfinity;
            Constantes(curva, out double k, out double alfa);
            double den = Math.Pow(corrente / pickup, alfa) - 1.0;
            return den <= 0 ? double.PositiveInfinity : dial * k / den;
        }
    }
}
