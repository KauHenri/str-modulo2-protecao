import copy
import docx

def update_cell_text(cell, text):
    p = cell.paragraphs[0]
    if p.runs:
        p.runs[0].text = text
    else:
        p.add_run(text)

def main():
    doc = docx.Document('Relatorio_Tecnico_Modulo2_Protecao_ANSI_Atualizado.docx')

    # 1. P18 - Resumo Geral
    doc.paragraphs[18].runs[0].text = (
        'Este reporte técnico estabelece os requisitos funcionais, restrições temporais de tempo real (STR), '
        'modelagem matemática analítica e arquitetura computacional do Módulo 2 (Software de Proteção de Sobrecorrente '
        'e Identificação de Curto-Circuito). O sistema opera como um Relé Digital Inteligente (IED - Intelligent Electronic '
        'Device) no contexto da automação de subestações elétricas sob as premissas da norma IEC 61850. O software é '
        'encarregado de capturar os pacotes digitais de telemetria de corrente trifásica (Ia, Ib, Ic sob URIs 99/1 e 99/2) '
        'emitidos pelas Merging Units (MUs / Módulo 1) em regime de difusão de rede (UDP), realizar a autodescoberta dinâmica '
        'de dispositivos de campo, instanciar threads de processamento estritamente concorrentes e isoladas para cada MU, '
        'e executar em tempo real as funções de proteção elétrica ANSI 50 (sobrecorrente instantânea) e ANSI 51 (sobrecorrente '
        'temporizada com curvas inversas segundo a norma internacional IEC 60255). Ao detectar violação dos limites de '
        'sobrecorrente ou falta franca, o sistema despacha imediatamente datagramas em UDP Broadcast sob URI padronizada 102/1 '
        'com status INICIO contendo comandos explícitos de abertura (trip) para o Módulo 6 (Relé Atuador de Manobra) e '
        'simultaneamente emite dados de telemetria circunstanciada para o supervisório do Módulo 3 e filtragem do Módulo 4. '
        'O projeto adota a linguagem C# no ambiente Microsoft Visual Studio (.NET Framework 4.7.2), combinando sockets UDP '
        'assíncronos (UdpClient), exclusão mútua por Mutex explícito nas regiões críticas e uma thread de supervisão '
        'Watchdog em segundo plano (IsBackground = true) com timeout de 3,0 segundos para descarte automático de dispositivos '
        'desconectados.'
    )

    # 2. P22, P23, P24, P25 - Interconexão de Módulos
    doc.paragraphs[22].runs[1].text = (
        'Disponibiliza os dados de corrente trifásica via UDP em taxa nominal de 100 ms (regime normal, URI: "99/1") '
        'ou 1 ms (transitório elétrico anômalo, URI: "99/2"), contendo identificador numérico idMU e amostras de corrente eficaz RMS.'
    )
    doc.paragraphs[23].runs[1].text = (
        'Monitora em UDP Broadcast as mensagens com URI "102/1" emitidas pelo Módulo 2 e opera o desarme físico dos contatos elétricos '
        '(ao constatar status_evento = "INICIO" e comando = "ABRIR") em tempo inferior a 10 ms.'
    )
    doc.paragraphs[24].runs[1].text = (
        'Captura os broadcasts com URI "102/1" (eventos de "INICIO" e "FIM") para sinalização visual de alarmes no mapa de Uberlândia, '
        'registro de eventos na série histórica (SOE) e atualização dinâmica do diagrama unifilar da subestação.'
    )
    doc.paragraphs[25].runs[1].text = (
        'Consome os dados de telemetria e os eventos sob URI "102/1" concorrentemente para processamento analítico, '
        'agregação estatística de faltas por idMU e regras de contingência do operador.'
    )

    # 3. P27 - Topologia
    doc.paragraphs[27].runs[0].text = (
        'A infraestrutura de comunicação da subestação inteligente adota uma rede Ethernet L3 com segmentação por VLANs '
        'dedicadas ao barramento de processo. As Merging Units (Módulo 1) emitem continuamente pacotes de telemetria em UDP Broadcast '
        '(URIs 99/1 e 99/2). O Módulo 2 atua conectado a esse barramento, interceptando os dados sem interferir na transmissão, '
        'e respondendo com comandos de alta prioridade de abertura (URI 102/1) para o atuador (Módulo 6) em caso de contingência, '
        'conforme detalhado na Figura 1.'
    )

    # 4. P35 e P36 - Cenários Operacionais
    doc.paragraphs[35].runs[1].text = (
        'Ocorre um curto-circuito bifásico ou trifásico franco no alimentador monitorado pela MU 1 (idMU = 1), '
        'elevando instantaneamente a corrente para 85 A (acima do pickup instantâneo Ip,50 = 50 A). A MU passa a transmitir pacotes '
        'urgentes em alta taxa (a cada 1 ms sob URI "99/2"). Na primeira iteração de processamento da thread da MU, constata-se '
        'a violação instantânea da função 50. O comando de TRIP com ordem de abertura ("ABRIR", URI "102/1", status "INICIO") '
        'é imediatamente despachado em broadcast. O relé do Módulo 6 (ESP32) comuta o disjuntor em menos de 10 ms, '
        'o Módulo 3 aciona o alerta vermelho no mapa e o Módulo 4 contabiliza o evento de proteção.'
    )
    doc.paragraphs[36].runs[1].text = (
        'Uma linha entra em sobrecarga térmica com corrente contínua de 25 A (superior ao pickup Ip,51 = 15 A, porém inferior '
        'ao pickup instantâneo Ip,50 = 50 A), sob dial TD = 0.5 na curva Normal Inversa da norma IEC 60255. A cada novo pacote '
        'recebido com intervalo delta_t, a thread da MU integra a energia no acumulador de tempo inverso. Após decorridos exatamente '
        '1,85 segundos de sobrecarga ininterrupta, o acumulador atinge 1,0 (100%), disparando o comando de TRIP temporizado em '
        'broadcast com URI "102/1", tipo_falha "ANSI_51", status_evento "INICIO" e comando "ABRIR".'
    )

    # 5. P77 - Título Tabela 5
    doc.paragraphs[77].runs[0].text = 'Tabela 5 – Estrutura do Pacote UDP Broadcast de TRIP e Alarme (Módulo 2 → Módulos 6, 3 e 4)'

    # 6. Tabela 1 (T1) - Requisitos
    t1 = doc.tables[1]
    update_cell_text(t1.rows[1].cells[2], 'Receber medições de corrente trifásica via datagramas UDP em formato JSON sob URIs "99/1" (regular) e "99/2" (urgente), contendo idMU (ou idDispositivo), timestamp, Ia, Ib e Ic.')
    update_cell_text(t1.rows[6].cells[2], 'Emitir datagrama em UDP Broadcast com URI "102/1", idMU, tipo_falha, status_evento ("INICIO" e "FIM"), comando "ABRIR", fase e corrente_rms para os Módulos 6, 3 e 4.')
    update_cell_text(t1.rows[10].cells[2], 'Descartar sem exceção de parada (crash) pacotes truncados, JSONs inválidos, URIs desconhecidas ou com tipos incorretos.')

    # 7. Tabela 4 (T8) - Medição (Módulo 1 -> Módulo 2)
    t8 = doc.tables[8]
    while len(t8.rows) < 8:
        new_tr = copy.deepcopy(t8.rows[-1]._tr)
        t8._tbl.append(new_tr)

    t8_data = [
        ['URI', 'String', '"99/1" ou "99/2"', 'Identificador de telemetria da Merging Unit: "99/1" (fluxo regular 100 ms) ou "99/2" (fluxo transitório/urgente 1 ms).'],
        ['idMU', 'Inteiro', '1', 'Identificador numérico do alimentador / bay monitorado (compatível também com "idDispositivo" de práticas anteriores).'],
        ['Ia', 'Float', '14.85', 'Corrente eficaz (RMS) da Fase A em Amperes medida pelo sensor da Merging Unit.'],
        ['Ib', 'Float', '15.12', 'Corrente eficaz (RMS) da Fase B em Amperes medida pelo sensor da Merging Unit.'],
        ['Ic', 'Float', '14.90', 'Corrente eficaz (RMS) da Fase C em Amperes medida pelo sensor da Merging Unit.'],
        ['numPacote', 'Inteiro', '1042', 'Contador sequencial incremental de datagramas para detecção de perdas de pacotes na rede.'],
        ['timestamp', 'String', '"2026-10-27T10:00:00Z"', 'Carimbo temporal da amostragem (padrão ISO 8601 ou Unix Epoch) para sincronismo e cálculo do delta_t.']
    ]

    for r_idx, row_vals in enumerate(t8_data, start=1):
        for c_idx, val in enumerate(row_vals):
            update_cell_text(t8.rows[r_idx].cells[c_idx], val)

    # 8. Tabela 5 (T9) - TRIP e Alarme (Módulo 2 -> Módulos 6, 3 e 4)
    t9 = doc.tables[9]
    t9_data = [
        ['URI', 'String', '"102/1"', 'Identificador padronizado do grupo para eventos de proteção do Módulo 2 (filtrado pelos Módulos 6, 3 e 4).'],
        ['idMU', 'Inteiro', '1', 'Identificador numérico do alimentador / disjuntor associado que sofreu a contingência de falta.'],
        ['tipo_falha', 'String', '"ANSI_50"', 'Classificação técnica do disparo: "ANSI_50" (instantâneo) ou "ANSI_51" (sobrecorrente temporizada IEC).'],
        ['status_evento', 'String', '"INICIO"', 'Transição do evento: "INICIO" (disparo do TRIP e alarme) ou "FIM" (normalização pós-abertura da chave).'],
        ['comando', 'String', '"ABRIR"', 'Ordem operacional imperativa para o relé físico do Módulo 6 (ESP32) comutar os contatos elétricos.'],
        ['fase', 'String', '"A"', 'Identificação da fase elétrica onde se constatou a sobrecorrente ("A", "B", "C" ou "TRIFASICA").'],
        ['corrente_rms', 'Float', '68.40', 'Magnitude da corrente eficaz calculada no instante exato do pickup (Amperes).'],
        ['timestamp', 'String', '"2026-10-27T10:00:00.125Z"', 'Carimbo de alta precisão (ISO 8601) para registro no histórico de eventos SOE do supervisório (Módulo 3).']
    ]

    for r_idx, row_vals in enumerate(t9_data, start=1):
        for c_idx, val in enumerate(row_vals):
            update_cell_text(t9.rows[r_idx].cells[c_idx], val)

    # 9. Tabela 6 (T10) - Testes
    t10 = doc.tables[10]
    update_cell_text(t10.rows[2].cells[1], 'Injeta degrau de corrente de 85 A (acima de Ip,50 = 50 A) a 1 ms sob URI "99/2".')
    update_cell_text(t10.rows[2].cells[2], 'Emissão de pacote de TRIP com URI "102/1", status_evento "INICIO", comando "ABRIR" e tipo_falha "ANSI_50" em < 5 ms.')
    update_cell_text(t10.rows[2].cells[3], 'Firmware do Módulo 6 (ESP32) intercepta URI 102/1 com status_evento "INICIO", aciona relé físico e confirma abertura.')

    update_cell_text(t10.rows[3].cells[1], 'Aplica corrente contínua de 25 A (Ip,51 = 15 A, TD = 0,5, Normal Inversa) sob URI "99/1".')
    update_cell_text(t10.rows[3].cells[2], 'Acúmulo térmico discreto e emissão de TRIP com URI "102/1", tipo_falha "ANSI_51", status "INICIO" no tempo exato da curva IEC.')
    update_cell_text(t10.rows[3].cells[3], 'Tempo decorrido coincide com a equação analítica da IEC 60255 e IHM do Módulo 3 atualiza o alarme.')

    # Salva o novo arquivo integrado mantendo 100% da formatação
    output_filename = 'Relatorio_Tecnico_Modulo2_Protecao_ANSI_Integrado.docx'
    doc.save(output_filename)
    print(f'SUCCESS: Saved to {output_filename}')

    # Tenta salvar também no arquivo original se o usuário fechou o Word
    try:
        doc.save('Relatorio_Tecnico_Modulo2_Protecao_ANSI_Atualizado.docx')
        print('SUCCESS: Also overwrote Relatorio_Tecnico_Modulo2_Protecao_ANSI_Atualizado.docx directly!')
    except Exception as e:
        print('NOTE: Original file is still open in Word by the user, so it was preserved untouched. Error:', e)

if __name__ == '__main__':
    main()
