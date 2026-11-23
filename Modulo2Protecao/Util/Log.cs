using System;
using System.Collections.Concurrent;

namespace Modulo2Protecao.Util
{
    /// <summary>
    /// Log thread-safe. As threads só enfileiram; a tela lê a fila no timer dela,
    /// assim nenhuma thread de proteção espera pela interface gráfica.
    /// </summary>
    public static class Log
    {
        private static readonly ConcurrentQueue<string> fila = new ConcurrentQueue<string>();

        public static void Info(string msg)
        {
            fila.Enqueue(DateTime.Now.ToString("HH:mm:ss.fff") + "  " + msg);
            while (fila.Count > 5000 && fila.TryDequeue(out _)) { }
        }

        public static bool TentarLer(out string linha) => fila.TryDequeue(out linha);
    }
}
