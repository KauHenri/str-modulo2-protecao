# Módulo 2 – Identificação de curto-circuito e proteção ANSI 50/51

Projeto da disciplina Sistemas em Tempo Real (FEELT/UFU).

O Módulo 2 recebe as medidas das MUs (Módulo 1), cria uma thread para cada MU,
executa as funções de proteção ANSI 50 (instantânea) e ANSI 51 (temporizada,
curvas IEC 60255) e avisa os outros módulos quando há curto.

O relatório técnico completo está em [`docs/Relatorio_Tecnico_Modulo2.pdf`](docs/Relatorio_Tecnico_Modulo2.pdf).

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

## Etapas de implementação

- [ ] Recepção UDP na porta 333 e leitura dos dois formatos
- [ ] Uma thread por MU + watchdog de 3 s
- [ ] Função 50 e envio do 102/1 `INICIO`
- [ ] Envio do 100/10 e do 102/1 `FIM`
- [ ] Função 51 com curvas IEC 60255
- [ ] Tela de parâmetros por MU (`config_mus.json`)
- [ ] Testes CT-01 a CT-06
