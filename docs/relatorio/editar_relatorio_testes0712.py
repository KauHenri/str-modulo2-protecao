"""Aplica as alterações dos testes de 07/12/2026 no Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado.docx
(versão de 23/11, a que gerou docs/Relatorio_Tecnico_Modulo2.pdf).

- Troca só o texto dentro dos <w:t> existentes (sem mexer em estilos, runs ou estrutura).
  Cada trecho antigo precisa aparecer exatamente uma vez no document.xml.
- Substitui as Figuras 4 e 5 (word/media/image4.png e image5.png) pelas de figuras/,
  geradas com: python gerar_figuras_relatorio.py 4 5

Uso: python editar_relatorio_testes0712.py <Alinhado.docx> <saida.docx>
"""
import os, sys, zipfile

origem, destino = sys.argv[1], sys.argv[2]
PASTA_FIGURAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figuras')
FIGURAS = {
    'word/media/image4.png': 'figura4_curvas_iec60255.png',
    'word/media/image5.png': 'figura5_sequencia_str.png',
}

TROCAS = [
    # Resumo geral
    ('de alarme para o Módulo 3 e de evento para o Módulo 4; quando o evento termina, envia o 102/1 com status FIM.',
     'de alarme para o Módulo 3 e, como integração opcional, de evento para o Módulo 4; quando o evento termina, envia o 102/1 com status FIM, repetindo a fase do INICIO.'),
    # 1.1 Módulo 1
    ('O Módulo 2 também envia à MU o pacote 100/10, avisando que o evento já foi reconhecido.',
     'O Módulo 2 também envia à MU o pacote 100/10, avisando que o evento já foi reconhecido. No protótipo do grupo, a MU é um ESP que mede cerca de 1 A em regime normal e de 4 a 8 A no curto simulado; por isso os pickups padrão do Módulo 2 são Ip,51 = 2 A e Ip,50 = 3 A.'),
    # 1.1 Módulo 4
    ('Usa o 102/1 nas consultas do usuário: o campo PCT_mod2 vale "trip" enquanto o último 102/1 da MU estiver com status "INICIO" (ex.: Ia &gt; 15A &amp;&amp; idMU = 3 &amp;&amp; PCT_mod2 = trip). Por isso o envio do "FIM" é obrigatório.',
     'Pelo enunciado da disciplina, monta suas regras sobre os pacotes do Módulo 1 e não depende do Módulo 2. Como integração opcional combinada no grupo, pode usar o 102/1 nas consultas do usuário: o campo PCT_mod2 vale "trip" enquanto o último 102/1 da MU estiver com status "INICIO" (ex.: Ia &gt; 2A &amp;&amp; idMU = 1 &amp;&amp; PCT_mod2 = trip). Por isso o Módulo 2 sempre envia o "FIM".'),
    # Tabela 1, restrição 6
    ('pelo hardware atuador (Módulo 6) e pelo sistema supervisório (Módulo 3).',
     'pelo hardware atuador (Módulo 6) e pelo sistema supervisório (Módulo 3). O envio usa o broadcast da sub-rede da placa de rede física (ex.: 10.10.127.255), calculado ao iniciar, para que VPNs e adaptadores virtuais não desviem o pacote; o endereço pode ser fixado no config_mus.json.'),
    # Cenário 1
    ('correntes nominais de carga (ex: 10 A).', 'correntes nominais de carga (ex: 1 A).'),
    # Cenário 2
    ('elevando instantaneamente a corrente para 85 A (acima do pickup instantâneo Ip,50 = 50 A).',
     'elevando instantaneamente a corrente para cerca de 6 A (acima do pickup instantâneo Ip,50 = 3 A).'),
    ('no diagrama unifilar e o Módulo 4 passa a considerar PCT_mod2 = trip para essa MU.',
     'no diagrama unifilar e, se usar a integração opcional, o Módulo 4 passa a considerar PCT_mod2 = trip para essa MU.'),
    ('Quando a corrente volta ao normal, o Módulo 2 envia o 102/1 com status "FIM".',
     'Quando a corrente volta ao normal, o Módulo 2 envia o 102/1 com status "FIM" e a mesma fase do INICIO.'),
    # Cenário 3
    ('corrente contínua de 25 A (superior ao pickup Ip,51 = 15 A, porém inferior ao pickup instantâneo Ip,50 = 50 A)',
     'corrente contínua de 2,5 A (superior ao pickup Ip,51 = 2 A, porém inferior ao pickup instantâneo Ip,50 = 3 A)'),
    ('((25/15)^0,02 − 1)), após cerca de 6,8 segundos',
     '((2,5/2)^0,02 − 1)), após cerca de 15,6 segundos'),
    # RF08
    ('quando a corrente da MU voltar abaixo do pickup da F51 depois do trip.',
     'quando a corrente da MU voltar abaixo do pickup da F51 depois do trip, repetindo a fase informada no INICIO.'),
    # Tabela 4
    ('[{"fase":"A","corrente":14.85}, ...]', '[{"fase":"A","corrente":1.02}, ...]'),
    # Tabela 5
    ('("A", "B", "C" ou "TRIFASICA"). Campo extra;', '("A", "B", "C" ou "TRIFASICA"). O FIM repete a fase do INICIO. Campo extra;'),
    ('>68.40<', '>5.57<'),
    ('do Módulo 3 e é usada pelo Módulo 4.', 'do Módulo 3 e pode ser usada pelo Módulo 4.'),
    # Tabela 8
    ('com correntes nominais de 12 A (abaixo de Ip,51).', 'com correntes nominais de 1 A (abaixo de Ip,51).'),
    ('degrau de corrente de 85 A (acima de Ip,50 = 50 A)', 'degrau de corrente de cerca de 6 A (acima de Ip,50 = 3 A)'),
    ('corrente contínua de 25 A (Ip,51 = 15 A, TD = 0,5, Normal Inversa)', 'corrente contínua de 2,5 A (Ip,51 = 2 A, TD = 0,5, Normal Inversa)'),
    ('o simulador volta a corrente para 10 A.', 'o simulador volta a corrente para 1 A.'),
    ('envia o 102/1 com status_evento "FIM" quando a corrente normaliza.',
     'envia o 102/1 com status_evento "FIM", com a mesma fase do INICIO, quando a corrente normaliza.'),
    # Conclusão
    ('ainda será confirmada nos testes do protótipo.',
     'ainda será confirmada nos testes do protótipo. Nos testes integrados de 07/12/2026, com o Módulo 1 (ESP) e o Módulo 6 na mesma rede, o Módulo 2 recebeu as medidas da MU, detectou pela função 50 os curtos acima do pickup e enviou o 102/1 INICIO, o 100/10 e o 102/1 FIM, e o relé do Módulo 6 abriu ao receber o 102/1 (ensaios CT-01, CT-02 e CT-05). Esses testes levaram a três ajustes: pickups padrão na escala do ESP (Ip,51 = 2 A e Ip,50 = 3 A), FIM com a mesma fase do INICIO e envio pelo broadcast da sub-rede da placa de rede física.'),
]

with zipfile.ZipFile(origem) as zin:
    xml = zin.read('word/document.xml').decode('utf-8')
    for antigo, novo in TROCAS:
        n = xml.count(antigo)
        if n != 1:
            sys.exit(f'ERRO: trecho aparece {n} vezes: {antigo[:80]}')
        xml = xml.replace(antigo, novo)
    with zipfile.ZipFile(destino, 'w') as zout:
        for item in zin.infolist():
            if item.filename == 'word/document.xml':
                dados = xml.encode('utf-8')
            elif item.filename in FIGURAS:
                with open(os.path.join(PASTA_FIGURAS, FIGURAS[item.filename]), 'rb') as f:
                    dados = f.read()
            else:
                dados = zin.read(item.filename)
            zout.writestr(item, dados)
print(f'{len(TROCAS)} trocas de texto e {len(FIGURAS)} figuras aplicadas -> {destino}')
