namespace Modulo2Protecao.Configuracao
{
    public enum TipoCurva
    {
        NormalInversa,
        MuitoInversa,
        ExtremamenteInversa
    }

    /// <summary>Parâmetros das funções 50 e 51 de uma MU (RF03).</summary>
    public class ParametrosProtecao
    {
        public TipoCurva curva { get; set; } = TipoCurva.NormalInversa;

        /// <summary>Pickup da F51 (A).</summary>
        public double pickup51 { get; set; } = 15.0;

        /// <summary>Dial de tempo (TD) da F51.</summary>
        public double dial { get; set; } = 0.5;

        /// <summary>Pickup da F50 (A).</summary>
        public double pickup50 { get; set; } = 50.0;

        /// <summary>Tempo para o acumulador da F51 voltar de 100% a 0% (arrefecimento).</summary>
        public double tempoResetMs { get; set; } = 1000.0;

        public ParametrosProtecao Copia() => (ParametrosProtecao)MemberwiseClone();
    }
}
