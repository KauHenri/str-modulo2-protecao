"""Aplica as alterações de 09/12/2026 no Relatorio_Tecnico_Modulo2_Protecao_ANSI_Alinhado_WiFi0812.docx.

- Escala real do ESP do Módulo 1: corrente nominal de cerca de 0,3 A.
- Pickups padrão apresentados: Ip,51 = 1 A e Ip,50 = 3 A (antes Ip,51 = 2 A).
- Exemplo da F51 passa a ser 2 A com Ip,51 = 1 A e TD = 0,5 -> cerca de 5,0 s.
- Troca só o texto dentro dos <w:t> existentes (sem mexer em estilos, runs ou estrutura).
  Cada trecho antigo precisa aparecer exatamente uma vez no document.xml.
- Substitui a Figura 4 (word/media/image4.png) pela de figuras/,
  gerada com: python gerar_figuras_relatorio.py 4

Uso: python editar_relatorio_pickup0912.py <WiFi0812.docx> <saida.docx>
"""
import os, sys, zipfile

origem, destino = sys.argv[1], sys.argv[2]
PASTA_FIGURAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figuras')
FIGURAS = {
    'word/media/image4.png': 'figura4_curvas_iec60255.png',
}

TROCAS = [
    # 1.1 Módulo 1
    ('mede cerca de 1 A em regime normal e de 4 a 8 A no curto simulado; por isso os pickups padrão do Módulo 2 são Ip,51 = 2 A e Ip,50 = 3 A.',
     'mede cerca de 0,3 A em regime normal e de 4 a 8 A no curto simulado; por isso os pickups padrão do Módulo 2 são Ip,51 = 1 A e Ip,50 = 3 A.'),
    # 1.1 Módulo 4 (exemplo de consulta)
    ('(ex.: Ia &gt; 2A &amp;&amp; idMU = 1', '(ex.: Ia &gt; 1A &amp;&amp; idMU = 1'),
    # Cenário 1
    ('correntes nominais de carga (ex: 1 A).', 'correntes nominais de carga (ex: 0,3 A).'),
    # Cenário 3
    ('corrente contínua de 2,5 A (superior ao pickup Ip,51 = 2 A, porém inferior ao pickup instantâneo Ip,50 = 3 A)',
     'corrente contínua de 2 A (superior ao pickup Ip,51 = 1 A, porém inferior ao pickup instantâneo Ip,50 = 3 A)'),
    ('((2,5/2)^0,02 − 1)), após cerca de 15,6 segundos',
     '((2/1)^0,02 − 1)), após cerca de 5,0 segundos'),
    # Tabela 4
    ('[{"fase":"A","corrente":1.02}, ...]', '[{"fase":"A","corrente":0.31}, ...]'),
    # Tabela 8
    ('com correntes nominais de 1 A (abaixo de Ip,51).', 'com correntes nominais de 0,3 A (abaixo de Ip,51).'),
    ('corrente contínua de 2,5 A (Ip,51 = 2 A, TD = 0,5, Normal Inversa)',
     'corrente contínua de 2 A (Ip,51 = 1 A, TD = 0,5, Normal Inversa)'),
    ('o simulador volta a corrente para 1 A.', 'o simulador volta a corrente para 0,3 A.'),
    # Conclusão
    ('pickups padrão na escala do ESP (Ip,51 = 2 A e Ip,50 = 3 A)',
     'pickups padrão na escala do ESP (Ip,51 = 1 A e Ip,50 = 3 A)'),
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
