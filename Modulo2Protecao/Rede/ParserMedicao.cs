using System;
using System.Globalization;
using Newtonsoft.Json.Linq;

namespace Modulo2Protecao.Rede
{
    /// <summary>
    /// Lê os pacotes 99/1 e 99/2 nos dois formatos aceitos (RF01):
    ///  - grupo (TR-01): idMU, numPct, timpeStamping, medidas: [{fase, corrente}, ...]
    ///  - mockup 1b:     idDispositivo, numPacote, Ia, Ib, Ic (sem URI)
    /// Qualquer outro pacote, ou JSON inválido, é descartado sem exceção (RR01, RI02).
    /// </summary>
    public static class ParserMedicao
    {
        public enum Resultado { Medicao, Ignorado, Invalido }

        public static Resultado TentarLer(string texto, double recebidoMs, out Medicao m)
        {
            m = null;
            JObject o;
            try { o = JObject.Parse(texto); }
            catch { return Resultado.Invalido; }

            string uri = (string)o["URI"] ?? "";
            if (uri != "" && uri != "99/1" && uri != "99/2")
                return Resultado.Ignorado; // 100/11, 102/1 (o nosso próprio), 104/1, 105/x, 106/x...

            try
            {
                m = new Medicao { uri = uri, recebidoMs = recebidoMs };

                JToken id = o["idMU"] ?? o["idDispositivo"];
                if (id == null) return Resultado.Invalido;
                m.idMU = id.Value<int>();
                m.numPct = (o["numPct"] ?? o["numPacote"])?.Value<long>() ?? 0;

                if (o["medidas"] is JArray medidas)
                {
                    bool achou = false;
                    foreach (JToken med in medidas)
                    {
                        string fase = ((string)med["fase"] ?? "").Trim().ToUpperInvariant();
                        JToken c = med["corrente"];
                        if (c == null) continue;
                        double v = Convert.ToDouble(c, CultureInfo.InvariantCulture);
                        if (fase == "A") { m.Ia = v; achou = true; }
                        else if (fase == "B") { m.Ib = v; achou = true; }
                        else if (fase == "C") { m.Ic = v; achou = true; }
                    }
                    if (!achou) return Resultado.Invalido;
                }
                else if (o["Ia"] != null || o["Ib"] != null || o["Ic"] != null)
                {
                    m.Ia = o["Ia"]?.Value<double>() ?? 0;
                    m.Ib = o["Ib"]?.Value<double>() ?? 0;
                    m.Ic = o["Ic"]?.Value<double>() ?? 0;
                }
                else
                {
                    return Resultado.Invalido;
                }

                if (double.IsNaN(m.Ia + m.Ib + m.Ic) || double.IsInfinity(m.Ia + m.Ib + m.Ic))
                    return Resultado.Invalido;

                return Resultado.Medicao;
            }
            catch
            {
                m = null;
                return Resultado.Invalido;
            }
        }
    }
}
