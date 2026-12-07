using System;
using System.Collections.Generic;
using System.IO;
using Modulo2Protecao.Util;
using Newtonsoft.Json;
using Newtonsoft.Json.Converters;

namespace Modulo2Protecao.Configuracao
{
    /// <summary>
    /// Conteúdo do config_mus.json: porta, watchdog, perfil padrão e parâmetros por MU.
    /// MU sem entrada própria usa o perfil "padrao" (RR02).
    /// </summary>
    public class ConfigMUs
    {
        public int porta { get; set; } = 333;
        public int timeoutWatchdogMs { get; set; } = 3000;

        /// <summary>Broadcast dos envios (ex.: "10.10.127.255"). Vazio = calcula pela rede física.</summary>
        public string enderecoBroadcast { get; set; } = "";
        public ParametrosProtecao padrao { get; set; } = new ParametrosProtecao();
        public Dictionary<int, ParametrosProtecao> mus { get; set; } = new Dictionary<int, ParametrosProtecao>();

        [JsonIgnore] public string Caminho { get; private set; }

        private readonly object trava = new object();

        private static readonly JsonSerializerSettings opcoes = new JsonSerializerSettings
        {
            Formatting = Formatting.Indented,
            Converters = { new StringEnumConverter() }
        };

        public static ConfigMUs Carregar(string caminho)
        {
            ConfigMUs cfg;
            try
            {
                cfg = File.Exists(caminho)
                    ? JsonConvert.DeserializeObject<ConfigMUs>(File.ReadAllText(caminho), opcoes) ?? new ConfigMUs()
                    : new ConfigMUs();
            }
            catch (Exception ex)
            {
                Log.Info("Erro lendo " + caminho + ": " + ex.Message + " (usando valores padrão)");
                cfg = new ConfigMUs();
            }
            cfg.Caminho = caminho;
            return cfg;
        }

        /// <summary>Cópia dos parâmetros da MU; a thread trabalha sempre com uma cópia.</summary>
        public ParametrosProtecao Obter(int idMU)
        {
            lock (trava)
                return (mus.TryGetValue(idMU, out var p) ? p : padrao).Copia();
        }

        public void Definir(int idMU, ParametrosProtecao p)
        {
            lock (trava)
            {
                mus[idMU] = p.Copia();
                Salvar();
            }
        }

        private void Salvar()
        {
            try { File.WriteAllText(Caminho, JsonConvert.SerializeObject(this, opcoes)); }
            catch (Exception ex) { Log.Info("Erro salvando " + Caminho + ": " + ex.Message); }
        }
    }
}
