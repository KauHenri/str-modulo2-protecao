"""Aplica as alterações de 08/12/2026 no Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado_Testes0712.docx.

- Rede do protótipo: os testes do grupo foram feitos na rede Wi-Fi do laboratório
  (a Ethernet L3 com VLANs fica como a arquitetura de uma subestação real).
- Módulo 1 envia o 99/1 a cada 50 ms (TR-01), não 100 ms.
- Módulo 4 confirmou que recebe o 102/1 (deixa de ser integração opcional).
- Troca só o texto dentro dos <w:t> existentes (sem mexer em estilos, runs ou estrutura).
  Cada trecho antigo precisa aparecer exatamente uma vez no document.xml.
- Substitui a Figura 1 (word/media/image1.png) pela de figuras/,
  gerada com: python gerar_figuras_relatorio.py 1

Uso: python editar_relatorio_wifi0812.py <Testes0712.docx> <saida.docx>
"""
import os, sys, zipfile

origem, destino = sys.argv[1], sys.argv[2]
PASTA_FIGURAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figuras')
FIGURAS = {
    'word/media/image1.png': 'figura1_topologia_subestacao.png',
}

TROCAS = [
    # Resumo geral: Módulo 4 recebe o 102/1
    ('de alarme para o Módulo 3 e, como integração opcional, de evento para o Módulo 4;',
     'de alarme para o Módulo 3 e de evento para o Módulo 4;'),
    # 1.1 Módulo 1: taxa do 99/1 (TR-01)
    ('a cada 100 ms no regime normal', 'a cada 50 ms no regime normal'),
    # 1.1 Módulo 4
    ('Pelo enunciado da disciplina, monta suas regras sobre os pacotes do Módulo 1 e não depende do Módulo 2. Como integração opcional combinada no grupo, pode usar o 102/1 nas consultas do usuário:',
     'Monta suas regras sobre os pacotes do Módulo 1 e, como confirmado no grupo, também recebe o 102/1 do Módulo 2 e o usa nas consultas do usuário:'),
    # 1.2 Topologia: rede do protótipo
    ('A infraestrutura de comunicação da subestação inteligente adota uma rede Ethernet L3 com segmentação por VLANs dedicadas ao barramento de processo. As Merging Units (Módulo 1) emitem',
     'Em uma subestação real, a infraestrutura de comunicação adota uma rede Ethernet L3 com segmentação por VLANs dedicadas ao barramento de processo. No protótipo do grupo, todos os módulos ficam na mesma rede Wi-Fi do laboratório, na mesma sub-rede; como o envio é por UDP broadcast, o funcionamento é o mesmo nos dois meios, mas o Wi-Fi tem atraso mais variável e mais perda de pacotes, cobertos pela contagem de perdidos e pelo watchdog. As Merging Units (Módulo 1) emitem'),
    ('O Módulo 2 atua conectado a esse barramento, interceptando',
     'O Módulo 2 atua conectado a essa rede, interceptando'),
    # Legenda da Figura 1
    ('integração do Módulo 2 via barramento IEC 61850.',
     'integração do Módulo 2 na rede Wi-Fi do protótipo.'),
    # Cenário 2
    ('no diagrama unifilar e, se usar a integração opcional, o Módulo 4 passa',
     'no diagrama unifilar e o Módulo 4 passa'),
    # Tabela 1, restrição 6: exemplo do broadcast da sub-rede
    ('(ex.: 10.10.127.255)', '(ex.: 192.168.1.255 no Wi-Fi do laboratório)'),
    # Tabela do watchdog
    ('Com taxa de amostragem de 100 ms, 3,0 s representam 30 pacotes',
     'Com taxa de amostragem de 50 ms, 3,0 s representam 60 pacotes'),
    # Tabela 4
    ('medidas normais (a cada 100 ms)', 'medidas normais (a cada 50 ms)'),
    # Tabela 5
    ('pode ser usada pelo Módulo 4', 'é usada pelo Módulo 4'),
    # Tabela 8
    ('Gera fluxo a 100 ms', 'Gera fluxo a 50 ms'),
    # Conclusão
    ('com o Módulo 1 (ESP) e o Módulo 6 na mesma rede,',
     'com o Módulo 1 (ESP) e o Módulo 6 na mesma rede Wi-Fi,'),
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
print(f'{len(TROCAS)} trocas de texto e {len(FIGURAS)} figura aplicadas -> {destino}')
