namespace Modulo2Protecao.Rede
{
    /// <summary>Uma medição já convertida, independente do formato que chegou.</summary>
    public class Medicao
    {
        public int idMU;
        public string uri;          // "99/1", "99/2" ou "" (mockup 1b não manda URI)
        public long numPct;
        public double Ia, Ib, Ic;   // correntes RMS (A)
        public double recebidoMs;   // Relogio.AgoraMs na chegada do pacote

        public double Imax(out string fase)
        {
            fase = "A";
            double m = Ia;
            if (Ib > m) { m = Ib; fase = "B"; }
            if (Ic > m) { m = Ic; fase = "C"; }
            return m;
        }
    }
}
