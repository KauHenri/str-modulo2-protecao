using System;
using System.Globalization;
using Newtonsoft.Json;

namespace Modulo2Protecao.Rede
{
    /// <summary>Monta os pacotes enviados pelo Módulo 2 (Tabelas 5 e 6 do relatório).</summary>
    public static class Pacotes
    {
        /// <summary>102/1 – evento de proteção para os Módulos 3, 4 e 6.</summary>
        public static string Evento102(int idMU, string tipoFalha, bool inicio, string fase, double correnteRms)
        {
            return JsonConvert.SerializeObject(new
            {
                URI = "102/1",
                idMU,
                tipo_falha = tipoFalha,                 // "ANSI_50" ou "ANSI_51"
                status_evento = inicio ? "INICIO" : "FIM",
                comando = "ABRIR",                     // informativo; o Módulo 6 não lê
                fase,
                corrente_rms = Math.Round(correnteRms, 2),
                timestamp = DateTime.UtcNow.ToString("yyyy-MM-ddTHH:mm:ss.fffZ", CultureInfo.InvariantCulture)
            });
        }

        /// <summary>
        /// Monta os pacotes uma vez ao iniciar. Sem isso, o primeiro trip paga a compilação JIT
        /// do serializador (medido: ~16 ms, acima da meta de 5 ms do RTR01).
        /// </summary>
        public static void Aquecer()
        {
            Evento102(0, "ANSI_50", true, "A", 0);
            Controle100_10(0);
            ParserMedicao.TentarLer("{\"URI\":\"99/1\",\"idMU\":0,\"medidas\":[{\"fase\":\"A\",\"corrente\":0}]}", 0, out _);
        }

        /// <summary>100/10 – avisa a MU que o evento foi reconhecido (comando = 0).</summary>
        public static string Controle100_10(int idMU)
        {
            return JsonConvert.SerializeObject(new
            {
                URI = "100/10",
                idMU,
                comando = 0,
                parametro1 = 0,
                parametro2 = ""
            });
        }
    }
}
