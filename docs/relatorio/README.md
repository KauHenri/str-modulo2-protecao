# Fontes do relatório técnico

| Arquivo | O que é |
|---|---|
| `Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado_Pickup0912.docx` | **Versão atual do relatório** (gerou `../Relatorio_Tecnico_Modulo2.pdf`). É a de 08/12 com a escala real do ESP: corrente nominal de 0,3 A, Ip,51 = 1 A, Ip,50 = 3 A e exemplo da F51 com 2 A (≈ 5,0 s); Figura 4 nova. |
| `editar_relatorio_pickup0912.py` | Script que gerou a versão atual a partir da `..._WiFi0812.docx`: troca só trechos de texto e a Figura 4. |
| `Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado_WiFi0812.docx` | Versão de 08/12: protótipo na rede Wi-Fi do laboratório, 99/1 a cada 50 ms, Módulo 4 recebendo o 102/1 e Figura 1 nova. |
| `editar_relatorio_wifi0812.py` | Script que gerou a versão de 08/12 a partir da `..._Testes0712.docx`. |
| `Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado_Testes0712.docx` | Versão anterior: a de 23/11 com as mudanças dos testes de 07/12/2026. |
| `editar_relatorio_testes0712.py` | Script que gerou a versão anterior (07/12) a partir do `..._Alinhado.docx` de 23/11 (no Google Drive): troca só os trechos de texto, sem mexer em estilos ou estrutura, e substitui as Figuras 4 e 5. |
| `gerar_figuras_relatorio.py` | Gera as figuras em `figuras/`. Os pickups padrão (1 A e 3 A) e a corrente de curto do exemplo (6 A) estão no topo do arquivo. |
| `figuras/` | As 5 figuras do relatório atual. As 2 e 3 foram extraídas do `.docx`; a 1 (08/12), a 4 e a 5 foram geradas pelo script. |
| `gerar_relatorio_tecnico_v3.py`, `apply_standardization.py` | Geradores antigos (outubro). Montam uma versão anterior do relatório, sem o 100/10, a Tabela 7 e outras partes. Ficam só como histórico: **não use para gerar o relatório atual.** |

## Regerar as figuras 1, 4 e 5

Precisa de `matplotlib` e `numpy`:

```
pip install matplotlib numpy
python gerar_figuras_relatorio.py 1 4 5
```

Sem argumentos, o script gera as 5 figuras. A figura 2 do relatório atual foi editada depois deste script, por isso é melhor regerar só as que mudaram.

## Gerar o PDF

Abra o `.docx` no Word, atualize o Sumário (botão direito > Atualizar campo > Atualizar índice inteiro) e exporte como PDF para `../Relatorio_Tecnico_Modulo2.pdf`.
