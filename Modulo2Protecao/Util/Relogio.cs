using System.Diagnostics;

namespace Modulo2Protecao.Util
{
    /// <summary>
    /// Relógio monotônico do Módulo 2. Usado para medir o delta_t da F51,
    /// o watchdog e a latência (os relógios dos módulos não são sincronizados).
    /// </summary>
    public static class Relogio
    {
        private static readonly Stopwatch sw = Stopwatch.StartNew();

        public static double AgoraMs => sw.Elapsed.TotalMilliseconds;
    }
}
