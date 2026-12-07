# Fontes do relatório técnico

| Arquivo | O que é |
|---|---|
| `Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado_Testes0712.docx` | **Versão atual do relatório.** É a versão de 23/11 (a que gerou `../Relatorio_Tecnico_Modulo2.pdf`) com as mudanças dos testes de 07/12/2026. |
| `editar_relatorio_testes0712.py` | Script que gerou a versão atual a partir do `..._Alinhado.docx` de 23/11 (no Google Drive): troca só os trechos de texto, sem mexer em estilos ou estrutura, e substitui as Figuras 4 e 5. |
| `gerar_figuras_relatorio.py` | Gera as figuras em `figuras/`. Os pickups padrão (2 A e 3 A) e a corrente de curto do exemplo (6 A) estão no topo do arquivo. |
| `figuras/` | As 5 figuras do relatório atual. As 1, 2 e 3 foram extraídas do `.docx`; a 4 e a 5 foram geradas pelo script na escala nova. |
| `gerar_relatorio_tecnico_v3.py`, `apply_standardization.py` | Geradores antigos (outubro). Montam uma versão anterior do relatório, sem o 100/10, a Tabela 7 e outras partes. Ficam só como histórico: **não use para gerar o relatório atual.** |

## Regerar as figuras 4 e 5

Precisa de `matplotlib` e `numpy`:

```
pip install matplotlib numpy
python gerar_figuras_relatorio.py 4 5
```

Sem argumentos, o script gera as 5 figuras. As figuras 1 e 2 do relatório atual foram editadas depois deste script, por isso é melhor regerar só as que mudaram.

## Gerar o PDF

Abra o `.docx` no Word, atualize o Sumário (botão direito > Atualizar campo > Atualizar índice inteiro) e exporte como PDF para `../Relatorio_Tecnico_Modulo2.pdf`.
