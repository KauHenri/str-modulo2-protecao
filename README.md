# Módulo 2 – Identificação de curto-circuito e proteção ANSI 50/51

Projeto da disciplina Sistemas em Tempo Real (FEELT/UFU).

O Módulo 2 recebe as medidas das MUs (Módulo 1), cria uma thread para cada MU,
executa as funções de proteção ANSI 50 (instantânea) e ANSI 51 (temporizada,
curvas IEC 60255) e avisa os outros módulos quando há curto.

O relatório técnico completo está em [`docs/Relatorio_Tecnico_Modulo2.pdf`](docs/Relatorio_Tecnico_Modulo2.pdf).
As fontes (o `.docx` atual, as figuras e os scripts que as geram) estão em [`docs/relatorio/`](docs/relatorio/).

## Executáveis

Os programas já compilados (Release) estão na página de [Releases](../../releases) (`Modulo2_executaveis.zip`)
e também na pasta [`executaveis/`](executaveis/). Rodam no Windows 10/11 sem instalar nada.

| Programa | Arquivo |
|---|---|
| Módulo 2 | `Modulo2/Modulo2Protecao.exe` |
| Mockup 1b (simulador de MUs, porta 333) | `Mockup1b/Pratica2.exe` |

O `.exe` precisa dos arquivos que estão na mesma pasta (`.dll` e, no Módulo 2, o `config_mus.json`).

## Tecnologia

- C# / Windows Forms, .NET Framework 4.7.2 (Visual Studio 2022)
- UDP broadcast, mensagens JSON, porta **333** (comum ao grupo)
- Rede do protótipo: Wi-Fi do laboratório. O envio usa o broadcast da sub-rede da placa de rede física
  (ex.: `192.168.1.255`); o endereço pode ser fixado no `config_mus.json`.

## Pacotes (contrato com o grupo)

| URI | Quem envia | Quem recebe | O que o Módulo 2 faz |
|---|---|---|---|
| 99/1 | Módulo 1 | Todos | Recebe: medidas normais (a cada 50 ms) |
| 99/2 | Módulo 1 | Todos | Recebe: medidas urgentes (até a cada 1 ms) |
| 100/10 | Módulo 2 | Módulo 1 | Envia: avisa a MU que o evento foi reconhecido (`comando = 0`) |
| 102/1 | Módulo 2 | Módulos 3, 4 e 6 | Envia: `INICIO` (trip/abertura) e `FIM` do evento |
| 100/11, 104/1, 105/x, 106/x | Outros | Outros | Ignora |

Exemplo de 102/1:

```json
{"URI": "102/1", "idMU": 1, "tipo_falha": "ANSI_50", "status_evento": "INICIO",
 "comando": "ABRIR", "fase": "A", "corrente_rms": 5.57,
 "timestamp": "2026-12-07T10:00:00.125Z"}
```

O `FIM` repete a fase do `INICIO`.

O Módulo 2 aceita dois formatos de medida:

- formato do grupo (TR-01): `idMU`, `numPct`, `timpeStamping`, `medidas: [{"fase":"A","corrente":...}, ...]`
- formato do mockup 1b: `idDispositivo`, `numPacote`, `Ia`, `Ib`, `Ic`

## Parâmetros padrão (`config_mus.json`)

Na escala do ESP do Módulo 1 (≈ 1 A normal, 4 a 8 A no curto):

| Parâmetro | Valor |
|---|---|
| Pickup F51 | 2 A |
| Pickup F50 | 3 A |
| Curva / Dial | Normal Inversa / 0,5 |
| Reset F51 | 1000 ms |
| Watchdog | 3 s sem pacotes |

Exemplo da F51: 2,5 A → trip em ≈ 15,6 s. Os parâmetros podem ser diferentes para cada MU.

## Como compilar

1. Abra `Modulo2Protecao.sln` no Visual Studio 2022 (carga ".NET desktop").
2. Na primeira compilação o NuGet baixa o `Newtonsoft.Json` sozinho.
3. Rode (F5), escolha a porta e clique em **Iniciar**.

O código-fonte do mockup está em `materiais/mockups/mockup-modulo-1b/` (`Pratica2.sln`). Mudanças em relação ao original:
porta 333 e `ReuseAddress` no socket (para rodar no mesmo PC que o Módulo 2).

## Estrutura do código

| Arquivo | O que faz |
|---|---|
| `Rede/ComunicacaoUdp.cs` | Socket UDP: thread receptora e envio em broadcast |
| `Rede/ParserMedicao.cs` | Lê 99/1 e 99/2 nos dois formatos; descarta inválidos e pacotes de outros módulos |
| `Rede/Pacotes.cs` | Monta 102/1 e 100/10 |
| `Protecao/GerenciadorMUs.cs` | Despachante (MU nova → thread nova) e watchdog de 3 s |
| `Protecao/ThreadMU.cs` | Thread e fila de cada MU; envia os pacotes e mede a latência |
| `Protecao/ProtecaoMU.cs` | Máquina de estados das funções 50/51 (sem rede, fácil de testar) |
| `Protecao/CurvasIEC.cs` | Fórmula das curvas IEC 60255 |
| `Configuracao/*` | Parâmetros por MU e `config_mus.json` |
| `FormPrincipal.cs` | Tela: MUs, parâmetros e log (só lê; não entra no caminho do trip) |

## Etapas de implementação

- [x] Recepção UDP na porta 333 e leitura dos dois formatos
- [x] Uma thread por MU + watchdog de 3 s
- [x] Função 50 e envio do 102/1 `INICIO`
- [x] Envio do 100/10 e do 102/1 `FIM`
- [x] Função 51 com curvas IEC 60255 (2,5 A / Ip 2 A / TD 0,5 NI → ~15,6 s)
- [x] Tela de parâmetros por MU (`config_mus.json`)
- [x] Testes com o mockup (F50, F51, FIM, watchdog, várias MUs; latência do trip 0,3–0,8 ms)
- [x] Teste integrado em 07/12/2026 com o Módulo 1 (ESP) e o Módulo 6 na rede Wi-Fi: o relé abriu (CT-01, CT-02, CT-05)
- [x] Executáveis prontos em `executaveis/`
- [ ] Gráfico de corrente por MU (opcional)
