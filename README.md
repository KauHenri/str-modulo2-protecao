# Módulo 2 – Identificação de curto-circuito e proteção ANSI 50/51

Projeto da disciplina Sistemas em Tempo Real (FEELT/UFU).

O Módulo 2 recebe as medidas das MUs (Módulo 1), cria uma thread para cada MU,
executa as funções de proteção ANSI 50 (instantânea) e ANSI 51 (temporizada,
curvas IEC 60255) e avisa os outros módulos quando há curto.

O relatório técnico completo está em [`docs/Relatorio_Tecnico_Modulo2.pdf`](docs/Relatorio_Tecnico_Modulo2.pdf).
As fontes (o `.docx` atual, as figuras e os scripts que as geram) estão em [`docs/relatorio/`](docs/relatorio/).

## Tecnologia

- C# / Windows Forms, .NET Framework 4.7.2 (Visual Studio 2022)
- UDP broadcast, mensagens JSON, porta **333** (comum ao grupo)

## Pacotes (contrato com o grupo)

| URI | Quem envia | Quem recebe | O que o Módulo 2 faz |
|---|---|---|---|
| 99/1 | Módulo 1 | Todos | Recebe: medidas normais (a cada 100 ms) |
| 99/2 | Módulo 1 | Todos | Recebe: medidas urgentes (até a cada 1 ms) |
| 100/10 | Módulo 2 | Módulo 1 | Envia: avisa a MU que o evento foi reconhecido (`comando = 0`) |
| 102/1 | Módulo 2 | Módulos 3, 4 e 6 | Envia: `INICIO` (trip/abertura) e `FIM` do evento |
| 100/11, 104/1, 105/x, 106/x | Outros | Outros | Ignora |

Exemplo de 102/1:

```json
{"URI": "102/1", "idMU": 1, "tipo_falha": "ANSI_50", "status_evento": "INICIO",
 "timestamp": "2026-10-27T10:00:00.125Z"}
```

O Módulo 2 aceita dois formatos de medida:

- formato do grupo (TR-01): `idMU`, `numPct`, `timpeStamping`, `medidas: [{"fase":"A","corrente":...}, ...]`
- formato do mockup 1b: `idDispositivo`, `numPacote`, `Ia`, `Ib`, `Ic`

## Como abrir

1. Abra `Modulo2Protecao.sln` no Visual Studio 2022 (carga ".NET desktop").
2. Na primeira compilação o NuGet baixa o `Newtonsoft.Json` sozinho.
3. Rode (F5), escolha a porta e clique em **Iniciar**.
   - Porta do grupo: **333**. O mockup da prática 3 envia na **12345**: para testar com ele, troque a porta na tela.

## Estrutura do código

| Arquivo | O que faz |
|---|---|
| `Rede/ComunicacaoUdp.cs` | Socket UDP: thread receptora e envio em broadcast |
| `Rede/ParserMedicao.cs` | Lê 99/1 e 99/2 nos dois formatos; descarta inválidos e pacotes de outros módulos |
| `Rede/Pacotes.cs` | Monta 102/1 e 100/10 |
| `Protecao/GerenciadorMUs.cs` | Despachante (MU nova → thread nova) e watchdog de 3 s |
| `Protecao/ThreadMU.cs` | Thread e fila de cada MU; envia os pacotes |
| `Protecao/ProtecaoMU.cs` | Máquina de estados das funções 50/51 (sem rede, fácil de testar) |
| `Protecao/CurvasIEC.cs` | Fórmula das curvas IEC 60255 |
| `Configuracao/*` | Parâmetros por MU e `config_mus.json` |
| `FormPrincipal.cs` | Tela: MUs, parâmetros e log (só lê; não entra no caminho do trip) |

## Etapas de implementação

- [x] Recepção UDP na porta 333 e leitura dos dois formatos
- [x] Uma thread por MU + watchdog de 3 s
- [x] Função 50 e envio do 102/1 `INICIO`
- [x] Envio do 100/10 e do 102/1 `FIM`
- [x] Função 51 com curvas IEC 60255 (25 A / Ip 15 A / TD 0,5 NI → ~6,8 s)
- [x] Tela de parâmetros por MU (`config_mus.json`)
- [ ] Testar com o mockup e com os módulos dos colegas (CT-01 a CT-06)
- [ ] Gráfico de corrente por MU (opcional)
