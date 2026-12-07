# -*- coding: utf-8 -*-
"""
Gerador de Relatório Técnico de Engenharia (IEEE-830 / IEC 61850)
Módulo 2: Sistema de Identificação de Curto-Circuito e Funções de Proteção em Tempo Real (ANSI 50/51)
Disciplina: Sistemas em Tempo Real (STR) - FEELT / UFU
Versão 3.0 - Capa Acadêmica Limpa, Sumário Integrado, Tipografia Matemática OMML e 5 Diagramas Técnicos
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# Paleta de Cores de Engenharia
CLR_PRIMARY = RGBColor(27, 54, 93)      # Azul Marinho #1B365D
CLR_SECONDARY = RGBColor(44, 62, 80)    # Cinza Petróleo #2C3E50
CLR_BODY = RGBColor(45, 52, 54)         # Cinza Carvão Legível #2D3436
HEX_PRIMARY = "1B365D"
HEX_BORDER = "BDC3C7"
HEX_ROW_ALT = "F8FAFC"
HEX_CALLOUT_BG = "F0F4F8"

def add_equation_box(doc, omml_xml_content, eq_number_str):
    """
    Insere uma equação matemática nativa do Word (OMML) centralizada
    com numeração de equação no padrão de engenharia (1), (2)...
    """
    tbl = doc.add_table(rows=1, cols=2)
    tbl.autofit = False
    
    tblPr = tbl._element.xpath('w:tblPr')
    if tblPr:
        borders = (
            f'<w:tblBorders {nsdecls("w")}>\n'
            '  <w:top w:val="none"/>\n'
            '  <w:bottom w:val="none"/>\n'
            '  <w:left w:val="none"/>\n'
            '  <w:right w:val="none"/>\n'
            '  <w:insideH w:val="none"/>\n'
            '  <w:insideV w:val="none"/>\n'
            '</w:tblBorders>'
        )
        tblPr[0].append(parse_xml(borders))
        tblPr[0].append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9600" w:type="dxa"/>'))
        tblPr[0].append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
        
    tblGrid = parse_xml(f'<w:tblGrid {nsdecls("w")}><w:gridCol w:w="8600"/><w:gridCol w:w="1000"/></w:tblGrid>')
    tbl._element.insert(tbl._element.index(tblPr[0]) + 1, tblGrid)
    
    # Célula da equação (centro)
    c0 = tbl.rows[0].cells[0]
    c0_tcPr = c0._element.get_or_add_tcPr()
    c0_tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="8600" w:type="dxa"/>'))
    c0_tcPr.append(parse_xml(f'<w:vAlign {nsdecls("w")} w:val="center"/>'))
    
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.paragraph_format.space_before = Pt(4)
    p0.paragraph_format.space_after = Pt(4)
    p0._element.append(parse_xml(omml_xml_content))
    
    # Célula da numeração (direita)
    c1 = tbl.rows[0].cells[1]
    c1_tcPr = c1._element.get_or_add_tcPr()
    c1_tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="1000" w:type="dxa"/>'))
    c1_tcPr.append(parse_xml(f'<w:vAlign {nsdecls("w")} w:val="center"/>'))
    
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_before = Pt(4)
    p1.paragraph_format.space_after = Pt(4)
    r1 = p1.add_run(eq_number_str)
    r1.font.name = "Calibri"
    r1.font.size = Pt(10)
    r1.font.bold = True
    r1.font.color.rgb = CLR_SECONDARY
    
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def create_styled_table(doc, headers, data, col_widths, align_cols=None, title=None):
    """
    Cria uma tabela com formatação editorial profissional de engenharia:
    larguras rígidas em dxa, bordas elegantes, cabeçalho repetível e sem quebras de linha em células.
    """
    if title:
        p_tit = doc.add_paragraph()
        p_tit.paragraph_format.space_before = Pt(10)
        p_tit.paragraph_format.space_after = Pt(3)
        p_tit.paragraph_format.keep_with_next = True
        r = p_tit.add_run(title)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.name = "Calibri"
        r.font.color.rgb = CLR_SECONDARY
        
    num_rows = len(data) + 1
    num_cols = len(headers)
    table = doc.add_table(rows=num_rows, cols=num_cols)
    table.autofit = False
    
    total_w = sum(col_widths)
    
    tblPr = table._element.xpath('w:tblPr')
    if tblPr:
        borders_xml = (
            f'<w:tblBorders {nsdecls("w")}>\n'
            f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="{HEX_PRIMARY}"/>\n'
            f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="{HEX_PRIMARY}"/>\n'
            '  <w:left w:val="none"/>\n'
            '  <w:right w:val="none"/>\n'
            f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{HEX_BORDER}"/>\n'
            '  <w:insideV w:val="none"/>\n'
            '</w:tblBorders>'
        )
        tblPr[0].append(parse_xml(borders_xml))
        tblPr[0].append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{total_w}" w:type="dxa"/>'))
        tblPr[0].append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
        
    tblGrid = parse_xml(f'<w:tblGrid {nsdecls("w")}>' + ''.join([f'<w:gridCol w:w="{w}"/>' for w in col_widths]) + '</w:tblGrid>')
    table._element.insert(table._element.index(table._element.xpath('w:tblPr')[0]) + 1, tblGrid)
    
    # Cabeçalho
    header_tr = table.rows[0]._element.get_or_add_trPr()
    header_tr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
    header_tr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    
    for c_idx, cell in enumerate(table.rows[0].cells):
        w = col_widths[c_idx]
        tcPr = cell._element.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w}" w:type="dxa"/>'))
        tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{HEX_PRIMARY}"/>'))
        tcPr.append(parse_xml(f'<w:vAlign {nsdecls("w")} w:val="center"/>'))
        tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="120" w:type="dxa"/><w:bottom w:w="120" w:type="dxa"/><w:left w:w="140" w:type="dxa"/><w:right w:w="140" w:type="dxa"/></w:tcMar>')
        tcPr.append(tcMar)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(headers[c_idx])
        run.bold = True
        run.font.name = "Calibri"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)
        
    # Linhas de Dados
    for r_idx, row_data in enumerate(data):
        row = table.rows[r_idx + 1]
        trPr = row._element.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        bg_color = HEX_ROW_ALT if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, cell_value in enumerate(row_data):
            cell = row.cells[c_idx]
            w = col_widths[c_idx]
            tcPr = cell._element.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w}" w:type="dxa"/>'))
            if bg_color != "FFFFFF":
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{bg_color}"/>'))
            tcPr.append(parse_xml(f'<w:vAlign {nsdecls("w")} w:val="center"/>'))
            tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="80" w:type="dxa"/><w:bottom w:w="80" w:type="dxa"/><w:left w:w="120" w:type="dxa"/><w:right w:w="120" w:type="dxa"/></w:tcMar>')
            tcPr.append(tcMar)
            
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.05
            
            align = align_cols[c_idx] if align_cols else WD_ALIGN_PARAGRAPH.LEFT
            p.alignment = align
            
            run = p.add_run(str(cell_value))
            run.font.name = "Calibri"
            run.font.size = Pt(9.0)
            run.font.color.rgb = CLR_BODY
            
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

def add_callout(doc, text, title="DIRETRIZ TÉCNICA DE ENGENHARIA"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.autofit = False
    tblPr = tbl._element.xpath('w:tblPr')
    if tblPr:
        borders = (
            f'<w:tblBorders {nsdecls("w")}>\n'
            f'  <w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_PRIMARY}"/>\n'
            '  <w:top w:val="none"/>\n'
            '  <w:bottom w:val="none"/>\n'
            '  <w:right w:val="none"/>\n'
            '</w:tblBorders>'
        )
        tblPr[0].append(parse_xml(borders))
        tblPr[0].append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="9600" w:type="dxa"/>'))
        tblPr[0].append(parse_xml(f'<w:jc {nsdecls("w")} w:val="center"/>'))
        
    cell = tbl.cell(0, 0)
    tcPr = cell._element.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="9600" w:type="dxa"/>'))
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{HEX_CALLOUT_BG}"/>'))
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="140" w:type="dxa"/><w:bottom w:w="140" w:type="dxa"/><w:left w:w="200" w:type="dxa"/><w:right w:w="200" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    
    r_tit = p.add_run(f"[{title}] ")
    r_tit.bold = True
    r_tit.font.name = "Calibri"
    r_tit.font.size = Pt(9.5)
    r_tit.font.color.rgb = CLR_PRIMARY
    
    r_txt = p.add_run(text)
    r_txt.font.name = "Calibri"
    r_txt.font.size = Pt(9.5)
    r_txt.font.color.rgb = CLR_BODY
    
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

def add_styled_figure(doc, image_path, caption_title, caption_desc, width_inches=6.2):
    """
    Insere uma figura centralizada no documento Word com legenda técnica padronizada (IEEE/ABNT).
    """
    if not os.path.exists(image_path):
        print(f"Aviso: Imagem não encontrada: {image_path}")
        return
        
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    
    p_img.add_run().add_picture(image_path, width=Inches(width_inches))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(10)
    
    r_num = p_cap.add_run(caption_title + " – ")
    r_num.bold = True
    r_num.font.name = "Calibri"
    r_num.font.size = Pt(9.5)
    r_num.font.color.rgb = CLR_PRIMARY
    
    r_txt = p_cap.add_run(caption_desc)
    r_txt.italic = True
    r_txt.font.name = "Calibri"
    r_txt.font.size = Pt(9.0)
    r_txt.font.color.rgb = CLR_SECONDARY

def add_table_of_contents(doc):
    """
    Adiciona a página do Sumário com o campo de atualização nativo do Word
    e uma listagem elegante dos tópicos do documento.
    """
    h_toc = doc.add_heading("SUMÁRIO", level=1)
    h_toc.runs[0].font.color.rgb = CLR_PRIMARY
    h_toc.runs[0].font.name = "Calibri"
    h_toc.paragraph_format.space_after = Pt(12)
    
    # Campo TOC nativo do Word (atualizável com F9 no Word)
    p_fld = doc.add_paragraph()
    r_fld = p_fld.add_run()
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> TOC \o "1-3" \h \z \u </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    r_fld._r.append(fldChar1)
    r_fld._r.append(instrText)
    r_fld._r.append(fldChar2)
    r_fld._r.append(fldChar3)
    
    # Estrutura visual imediata para leitura prévia (sem necessidade de F9)
    itens_sumario = [
        ("RESUMO GERAL", "3"),
        ("1 – INTRODUÇÃO: VISÃO GERAL DA SOLUÇÃO", "3"),
        ("    1.1 – Propósito e Escopo", "3"),
        ("    1.2 – Topologia e Cenário Operacional da Subestação", "4"),
        ("    1.3 – Restrições do Produto e Considerações de Projeto", "5"),
        ("2 – REQUISITOS DO SISTEMA (PADRÃO IEEE-830)", "5"),
        ("    2.1 – Cenários de Uso Operacionais", "5"),
        ("    2.2 – Mapa de Requisitos e Validação", "6"),
        ("3 – MODELAGEM E ARQUITETURA DO SISTEMA", "7"),
        ("    3.1 – Arquitetura Concorrente de Software em Tempo Real", "7"),
        ("    3.2 – Máquina de Estados Finita (FSM) da Proteção", "8"),
        ("    3.3 – Formulação Analítica da Proteção de Sobrecorrente (IEC 60255)", "9"),
        ("    3.4 – Método de Integração Numérica por Acumulador Térmico", "10"),
        ("    3.5 – Diagrama de Sequência e Orçamento Temporal (STR)", "11"),
        ("4 – ESPECIFICAÇÃO DOS PACOTES DE DADOS E PLANO DE TESTES", "12"),
        ("    4.1 – Especificação dos Pacotes JSON de Comunicação", "12"),
        ("    4.2 – Plano de Testes, Validação e Demonstração", "13"),
        ("5 – CONCLUSÃO", "14")
    ]
    
    for tit, pag in itens_sumario:
        p_item = doc.add_paragraph()
        p_item.paragraph_format.line_spacing = 1.15
        p_item.paragraph_format.space_before = Pt(1)
        p_item.paragraph_format.space_after = Pt(1)
        
        # Alinhamento e guia de pontos
        is_h1 = not tit.startswith("    ")
        r_t = p_item.add_run(tit.strip())
        r_t.font.name = "Calibri"
        r_t.font.size = Pt(10 if is_h1 else 9.5)
        r_t.font.bold = is_h1
        r_t.font.color.rgb = CLR_PRIMARY if is_h1 else CLR_SECONDARY
        
        # Pontos tabulados simulados
        r_dots = p_item.add_run(" " + "." * (68 - len(tit.strip()) * 2) + " ")
        r_dots.font.name = "Calibri"
        r_dots.font.size = Pt(9)
        r_dots.font.color.rgb = RGBColor(189, 195, 199)
        
        r_p = p_item.add_run(pag)
        r_p.font.name = "Calibri"
        r_p.font.size = Pt(9.5)
        r_p.font.bold = is_h1
        r_p.font.color.rgb = CLR_PRIMARY if is_h1 else CLR_SECONDARY

def generate_report():
    doc = docx.Document()
    
    # Margens Padrão de Engenharia (A4: 210 x 297 mm, margens 25 mm)
    for s in doc.sections:
        s.top_margin = Inches(0.95)
        s.bottom_margin = Inches(0.95)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        
    # =========================================================================
    # CAPA ACADÊMICA LIMPA (PADRÃO UFU / FEELT - OPÇÃO 1)
    # =========================================================================
    
    # Cabeçalho Institucional
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(20)
    p_inst.paragraph_format.space_after = Pt(6)
    r_inst = p_inst.add_run(
        "UNIVERSIDADE FEDERAL DE UBERLÂNDIA - UFU\n"
        "FACULDADE DE ENGENHARIA ELÉTRICA - FEELT\n"
        "CURSO DE GRADUAÇÃO EM ENGENHARIA DE COMPUTAÇÃO\n"
        "LABORATÓRIO DE REDES INTELIGENTES - LRI"
    )
    r_inst.bold = True
    r_inst.font.name = "Calibri"
    r_inst.font.size = Pt(11)
    r_inst.font.color.rgb = CLR_SECONDARY
    
    # Espaçamento vertical para o título central
    p_sp1 = doc.add_paragraph()
    p_sp1.paragraph_format.space_before = Pt(110)
    
    # Título do Módulo
    p_mod = doc.add_paragraph()
    p_mod.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_mod = p_mod.add_run("MÓDULO 2:\nSISTEMA DE IDENTIFICAÇÃO DE CURTO-CIRCUITO E FUNÇÕES DE PROTEÇÃO EM TEMPO REAL (ANSI 50/51)")
    r_mod.bold = True
    r_mod.font.name = "Calibri"
    r_mod.font.size = Pt(16)
    r_mod.font.color.rgb = CLR_PRIMARY
    p_mod.paragraph_format.space_after = Pt(12)
    
    # Subtítulo de Requisitos
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run(
        "Reporte Técnico de Engenharia de Software em Tempo Real\n"
        "Modelagem Matemática, Arquitetura Concorrente e Requisitos (Padrão IEEE-830 / IEC 61850)\n"
        "Disciplina: Sistemas em Tempo Real (STR)"
    )
    r_sub.italic = True
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(10.5)
    r_sub.font.color.rgb = CLR_SECONDARY
    p_sub.paragraph_format.space_after = Pt(140)
    
    # Informações de Autoria e Docência
    p_aut = doc.add_paragraph()
    p_aut.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aut.paragraph_format.space_after = Pt(6)
    
    r_aut1 = p_aut.add_run("Execução e Pesquisa:\n")
    r_aut1.bold = True
    r_aut1.font.name = "Calibri"
    r_aut1.font.size = Pt(10)
    r_aut1.font.color.rgb = CLR_SECONDARY
    
    r_aut2 = p_aut.add_run("Equipe de Engenharia / Módulo 2\n\n")
    r_aut2.font.name = "Calibri"
    r_aut2.font.size = Pt(10.5)
    r_aut2.font.color.rgb = CLR_BODY
    
    r_doc1 = p_aut.add_run("Coordenação Geral do Projeto:\n")
    r_doc1.bold = True
    r_doc1.font.name = "Calibri"
    r_doc1.font.size = Pt(10)
    r_doc1.font.color.rgb = CLR_SECONDARY
    
    r_doc2 = p_aut.add_run("Prof. Dr. Alan Petrônio Pinheiro\n(FEELT/UFU - LRI)")
    r_doc2.font.name = "Calibri"
    r_doc2.font.size = Pt(10.5)
    r_doc2.font.color.rgb = CLR_BODY
    
    # Local e Ano no rodapé
    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(80)
    r_loc = p_loc.add_run("Uberlândia - MG\n2026")
    r_loc.bold = True
    r_loc.font.name = "Calibri"
    r_loc.font.size = Pt(10)
    r_loc.font.color.rgb = CLR_SECONDARY
    
    # Fim da Capa
    doc.add_page_break()
    
    # =========================================================================
    # PÁGINA 2: SUMÁRIO
    # =========================================================================
    add_table_of_contents(doc)
    doc.add_page_break()
    
    # =========================================================================
    # RESUMO GERAL
    # =========================================================================
    h_res = doc.add_heading("RESUMO GERAL", level=1)
    h_res.runs[0].font.color.rgb = CLR_PRIMARY
    h_res.runs[0].font.name = "Calibri"
    
    p_res = doc.add_paragraph()
    p_res.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_res.paragraph_format.line_spacing = 1.15
    p_res.paragraph_format.space_after = Pt(8)
    p_res.add_run(
        "Este reporte técnico estabelece os requisitos funcionais, restrições temporais de tempo real (STR), modelagem "
        "matemática analítica e arquitetura computacional do Módulo 2 (Software de Proteção de Sobrecorrente e Identificação de Curto-Circuito). "
        "O sistema opera como um Relé Digital Inteligente (IED - Intelligent Electronic Device) no contexto da automação de subestações "
        "elétricas sob as premissas da norma IEC 61850. O software é encarregado de capturar os pacotes digitais de telemetria "
        "de corrente trifásica (Ia, Ib, Ic) emitidos pelas Merging Units (MUs / Módulo 1) em regime de difusão de rede (UDP), realizar a "
        "autodescoberta dinâmica de dispositivos de campo, instanciar threads de processamento estritamente concorrentes e isoladas "
        "para cada MU, e executar em tempo real as funções de proteção elétrica ANSI 50 (sobrecorrente instantânea) e ANSI 51 (sobrecorrente "
        "temporizada com curvas inversas segundo a norma internacional IEC 60255). Ao detectar violação dos limites de sobrecorrente "
        "ou falta franca, o sistema despacha imediatamente datagramas em UDP Broadcast contendo comandos explícitos de abertura (trip) "
        "para o Módulo 6 (Relé Atuador de Manobra) e simultaneamente emite dados de telemetria circunstanciada para o supervisório do Módulo 3. "
        "O projeto adota a linguagem C# no ambiente Microsoft Visual Studio (.NET Framework 4.7.2), "
        "combinando sockets UDP assíncronos (UdpClient), exclusão mútua por Mutex explícito nas regiões críticas "
        "e uma thread de supervisão Watchdog em segundo plano (IsBackground = true) "
        "com timeout de 3,0 segundos para descarte automático de dispositivos desconectados."
    )
    
    # =========================================================================
    # SEÇÃO 1 - INTRODUÇÃO
    # =========================================================================
    h1 = doc.add_heading("1 – Introdução: Visão Geral da Solução", level=1)
    h1.runs[0].font.color.rgb = CLR_PRIMARY
    h1.runs[0].font.name = "Calibri"
    
    h1_1 = doc.add_heading("1.1 – Propósito e Escopo", level=2)
    h1_1.runs[0].font.color.rgb = CLR_SECONDARY
    h1_1.runs[0].font.name = "Calibri"
    
    p_11 = doc.add_paragraph()
    p_11.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_11.paragraph_format.line_spacing = 1.15
    p_11.add_run(
        "A modernização de Sistemas Elétricos de Potência (SEP) mediante a implantação da norma IEC 61850 substitui "
        "a tradicional fiação analógica cabeada por barramentos de processo Ethernet de alta velocidade. "
        "Nesta arquitetura, as Merging Units (MUs) digitalizam os sinais de corrente dos transformadores de corrente (TCs) "
        "e disponibilizam amostras de valores RMS na rede local. O propósito do Módulo 2 é atuar como a inteligência decisória "
        "de proteção, processando as grandezas elétricas em tempo hábil para evitar colapsos térmicos e mecânicos nos condutores e transformadores.\n\n"
        "O Módulo 2 relaciona-se de forma coordenada com os demais blocos da subestação inteligente:"
    )
    
    blocos = [
        ("Módulo 1 (Merging Unit / Hardware ou Mock): ", "Disponibiliza os dados de corrente trifásica via UDP em taxa nominal de 100 ms (regime normal) ou 1 ms (transitório elétrico anômalo)."),
        ("Módulo 6 (Dispositivo Atuador / Relé de Abertura): ", "Recebe a ordem de TRIP em broadcast emitido pelo Módulo 2 e opera o desarme físico dos contatos elétricos em tempo inferior a 10 ms."),
        ("Módulo 3 (Supervisório SCADA / Interface IHM): ", "Captura os broadcasts para sinalização visual de alarmes, registro de eventos na série histórica e indicação do disjuntor comutado."),
        ("Módulo 4 (Filtragem e Correlação de Eventos): ", "Consome os dados de corrente concorrentemente para processamento analítico de regras do operador.")
    ]
    for bt, bd in blocos:
        p_b = doc.add_paragraph(style='List Bullet')
        p_b.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_bt = p_b.add_run(bt)
        r_bt.bold = True
        p_b.add_run(bd)
        
    # Topologia da Subestação (FIGURA 1)
    h1_2_top = doc.add_heading("1.2 – Topologia e Cenário Operacional da Subestação", level=2)
    h1_2_top.runs[0].font.color.rgb = CLR_SECONDARY
    h1_2_top.runs[0].font.name = "Calibri"
    
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_top.paragraph_format.line_spacing = 1.15
    p_top.add_run(
        "A infraestrutura de comunicação da subestação inteligente adota uma rede Ethernet L3 com segmentação por VLANs "
        "dedicadas ao barramento de processo. As Merging Units (Módulo 1) emitem continuamente pacotes de telemetria "
        "em UDP Broadcast. O Módulo 2 atua conectado a esse barramento, interceptando os dados sem interferir na transmissão, "
        "e respondendo com comandos de alta prioridade de abertura para o atuador (Módulo 6) em caso de contingência, "
        "conforme detalhado na Figura 1."
    )
    
    add_styled_figure(
        doc,
        "figuras/figura1_topologia_subestacao.png",
        "Figura 1",
        "Topologia distribuída da subestação inteligente e integração do Módulo 2 via barramento IEC 61850."
    )
    
    h1_2 = doc.add_heading("1.3 – Restrições do Produto e Considerações de Projeto", level=2)
    h1_2.runs[0].font.color.rgb = CLR_SECONDARY
    h1_2.runs[0].font.name = "Calibri"
    
    restr_headers = ["Nº", "Restrição Técnica de Projeto", "Detalhamento e Justificativa de Engenharia"]
    restr_data = [
        ["1", "Transporte UDP Connectionless", "Uso exclusivo de datagramas UDP sem conexão para recepção e transmissão. Elimina overhead de handshake e janelamento TCP, minimizando o jitter."],
        ["2", "Payload Estruturado em JSON", "Serialização em texto claro JSON, facilitando a depuração em analisadores de protocolo (ex: Wireshark) e assegurando interoperabilidade com os demais grupos."],
        ["3", "Concorrência e Isolamento por Threads", "Uma thread de execução dedicada para cada MU conectada. Falhas numéricas ou bloqueios em um alimentador não afetam o desempenho dos demais bays."],
        ["4", "Timeout de Inatividade de 3,0 segundos", "Com taxa de amostragem de 100 ms, 3,0 s representam 30 pacotes perdidos consecutivos, atestando desconexão definitiva da MU sem ocorrência de falsos descartes."],
        ["5", "Dimensionamento de Capacidade", "Projetado para processar concorrentemente de 1 a 10 MUs simultâneas em um único nó computacional mantendo latência determinística."],
        ["6", "Comando de TRIP em Broadcast", "A ordem de abertura do relé é despachada em modo broadcast para garantir recepção simultânea pelo hardware atuador (Módulo 6) e pelo sistema supervisório (Módulo 3)."]
    ]
    create_styled_table(
        doc,
        restr_headers,
        restr_data,
        [800, 2800, 6000],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.JUSTIFY],
        title="Tabela 1 – Restrições e Premissas de Engenharia do Sistema"
    )
    
    doc.add_page_break()
    
    # =========================================================================
    # SEÇÃO 2 - REQUISITOS DO SISTEMA (IEEE-830)
    # =========================================================================
    h2 = doc.add_heading("2 – Requisitos do Sistema (Padrão IEEE-830)", level=1)
    h2.runs[0].font.color.rgb = CLR_PRIMARY
    h2.runs[0].font.name = "Calibri"
    
    h2_1 = doc.add_heading("2.1 – Cenários de Uso Operacionais", level=2)
    h2_1.runs[0].font.color.rgb = CLR_SECONDARY
    h2_1.runs[0].font.name = "Calibri"
    
    cenarios = [
        ("Cenário 1 — Operação Nominal em Regime Permanente: ",
         "As MUs ativas transmitem periodicamente correntes nominais de carga (ex: 10 A). As correntes das três fases permanecem abaixo do limiar de sobrecorrente temporizada (I < Ip,51). O despachante do Módulo 2 alimenta as filas correspondentes, as threads confirmam a estabilidade do sistema, o acumulador térmico permanece zerado e os temporizadores de watchdog são atualizados. Nenhum alarme é gerado."),
        
        ("Cenário 2 — Falta Franca / Curto-Circuito Severo (Atuação ANSI 50): ",
         "Ocorre um curto-circuito bifásico ou trifásico franco no alimentador monitorado pela MU_01, elevando instantaneamente a corrente para 85 A (acima do pickup instantâneo Ip,50 = 50 A). A MU passa a transmitir pacotes urgentes em alta taxa (a cada 1 ms). Na primeira iteração de processamento da thread da MU_01, constata-se a violação instantânea da função 50. O comando de TRIP com ordem de abertura ('ABRIR') é imediatamente despachado em broadcast. O relé do Módulo 6 desliga o disjuntor em menos de 10 ms e o Módulo 3 registra o alarme crítico."),
        
        ("Cenário 3 — Sobrecarga Moderada Contínua (Atuação ANSI 51 com Curva Inversa): ",
         "Uma linha entra em sobrecarga térmica com corrente contínua de 25 A (superior ao pickup Ip,51 = 15 A, porém inferior ao pickup instantâneo Ip,50 = 50 A), sob dial TD = 0.5 na curva Normal Inversa da norma IEC 60255. A cada novo pacote recebido com intervalo delta_t, a thread da MU integra a energia no acumulador de tempo inverso. Após decorridos exatamente 1,85 segundos de sobrecarga ininterrupta, o acumulador atinge 1,0 (100%), disparando o comando de TRIP temporizado em broadcast."),
        
        ("Cenário 4 — Sobrecarga Transitória com Arrefecimento (Reset Térmico): ",
         "A corrente sobe acima de Ip,51 devido à partida de um motor elétrico industrial de alta potência. O acumulador térmico da função 51 atinge 60% do limiar de atuação. Antes de atingir o disparo, a corrente retorna para o patamar nominal de regime. A thread detecta a normalização e aplica a taxa de resfriamento térmico (cooling), reduzindo progressivamente o acumulador até zero, impedindo atuações indevidas (falso positivo)."),
        
        ("Cenário 5 — Conexão e Desconexão Dinâmica de MUs (Autodescoberta e Watchdog): ",
         "Uma nova MU (MU_04) entra na subestação e envia seu primeiro datagrama. O despachante identifica o novo ID, aloca uma fila FIFO thread-safe e inicia uma nova thread dedicada. Minutos depois, a MU_02 é desconectada. O temporizador de watchdog constata que o último pacote da MU_02 ocorreu há mais de 3,0 segundos. O supervisor envia mensagem sentinela para a fila, finaliza a thread correspondente de forma limpa via join() e desaloca a memória.")
    ]
    for ct, cd in cenarios:
        p_c = doc.add_paragraph()
        p_c.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_c.paragraph_format.line_spacing = 1.15
        r_ct = p_c.add_run(ct)
        r_ct.bold = True
        r_ct.font.color.rgb = CLR_SECONDARY
        p_c.add_run(cd)
        p_c.paragraph_format.space_after = Pt(4)
        
    h2_2 = doc.add_heading("2.2 – Mapa de Requisitos e Validação (Padrão IEEE-830)", level=2)
    h2_2.runs[0].font.color.rgb = CLR_SECONDARY
    h2_2.runs[0].font.name = "Calibri"
    
    req_headers = ["Classe", "ID", "Descrição do Requisito de Engenharia", "Origem", "Prio", "Método de Validação"]
    req_data = [
        ["Funcional", "RF01", "Receber medições de corrente trifásica via datagramas UDP em formato JSON contendo id_mu, timestamp, Ia, Ib e Ic.", "Lousa / TR-01", "P1", "Captura de pacotes via socket e verificação de campos no log."],
        ["Funcional", "RF02", "Identificar dinamicamente novas MUs e instanciar thread dedicada exclusiva para o dispositivo.", "Lousa / Item 4", "P1", "Injeção de múltiplos IDs de MU pelo simulador e inspeção de threads ativas no SO."],
        ["Funcional", "RF03", "Parametrizar individualmente por MU os pickups 50/51, dial TD e curva IEC a partir de config_mus.json.", "Lousa / Item 2", "P1", "Edição do arquivo de configuração e validação de recarga dos parâmetros."],
        ["Funcional", "RF04", "Executar proteção instantânea ANSI 50 com disparo sem retardo intencional quando I >= Ip,50.", "Lousa / Item 1", "P1", "Aplicação de degrau de corrente de curto e medição do tempo de disparo."],
        ["Funcional", "RF05", "Executar proteção temporizada ANSI 51 com integração de curva inversa IEC 60255 (Normal, Muito, Extremamente Inversa).", "Lousa / Item 1", "P1", "Aplicação de sobrecarga contínua e comparação do tempo cronometrado com a fórmula analítica."],
        ["Funcional", "RF06", "Emitir datagrama em UDP Broadcast com dados da falta e comando de abertura 'ABRIR' para os Módulos 6 e 3.", "Lousa / Item 5-6", "P1", "Captura do datagrama no mock do relé na porta 5002 confirmando a ordem de desarme."],
        ["Funcional", "RF07", "Finalizar thread e liberar recursos de qualquer MU que interromper o tráfego por mais de 3,0 segundos.", "Lousa / Item 4", "P1", "Interrupção do envio de dados da MU no simulador e verificação do encerramento da thread."],
        ["Tempo Real", "RTR01", "Garantir latência de decisão da função 50 inferior a 5 ms a partir do recebimento no socket.", "Critério STR", "P1", "Cálculo do diferencial de carimbos temporais entre socket.recv e socket.send."],
        ["Tempo Real", "RTR02", "Isolamento temporal das filas de mensagens garantindo determinismo entre MUs concorrentes.", "Critério STR", "P1", "Sobrecarga de tráfego na MU_01 sem elevação do desvio padrão de resposta da MU_02."],
        ["Robustez", "RR01", "Descartar sem exceção de parada (crash) pacotes truncados, JSONs inválidos ou com tipos incorretos.", "Engenharia", "P2", "Injeção intencional de datagramas corrompidos e validação da resiliência do processo."],
        ["Robustez", "RR02", "Adotar parâmetros de proteção seguros (fallback padrão) caso uma MU desconhecida entre na rede.", "Engenharia", "P1", "Transmissão com ID não listado no JSON e verificação da aplicação do perfil 'default'."],
        ["Interface", "RI01", "Interface gráfica rica em Windows Forms integrando monitoramento de MUs, alarmes em tempo real e compatibilidade com Pratica2.exe.", "Engenharia", "P1", "Execução autônoma e validação integrada com o mockup executável do laboratório."]
    ]
    create_styled_table(
        doc,
        req_headers,
        req_data,
        [1100, 700, 3700, 1100, 600, 2400],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT],
        title="Tabela 2 – Especificação Formal de Requisitos do Sistema Módulo 2"
    )
    
    doc.add_page_break()
    
    # =========================================================================
    # SEÇÃO 3 - MODELAGEM E ARQUITETURA DO SISTEMA
    # =========================================================================
    h3 = doc.add_heading("3 – Modelagem e Arquitetura do Sistema", level=1)
    h3.runs[0].font.color.rgb = CLR_PRIMARY
    h3.runs[0].font.name = "Calibri"
    
    # 3.1 Arquitetura Concorrente de Software (FIGURA 2)
    h3_arch = doc.add_heading("3.1 – Arquitetura Concorrente de Software em Tempo Real", level=2)
    h3_arch.runs[0].font.color.rgb = CLR_SECONDARY
    h3_arch.runs[0].font.name = "Calibri"
    
    p_arch = doc.add_paragraph()
    p_arch.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_arch.paragraph_format.line_spacing = 1.15
    p_arch.add_run(
        "Para cumprir com o requisito mandatório de independência entre alimentadores e tempo de resposta determinístico, "
        "a arquitetura de software do Módulo 2 foi projetada sob o paradigma multithreading desacoplado por filas atômicas. "
        "A Thread Receptora UDP realiza a escuta contínua na porta de comunicação, extrai o identificador da Merging Unit e "
        "despacha a mensagem para a fila dedicada daquele dispositivo. Caso seja uma MU inédita, o despachante instancia dinamicamente "
        "uma nova thread de trabalho (Worker Thread). Paralelamente, uma thread Watchdog executa a cada 500 ms inspecionando o "
        "último carimbo de tempo de cada dispositivo para purgar instâncias inativas há mais de 3,0 s, conforme ilustrado na Figura 2."
    )
    
    add_styled_figure(
        doc,
        "figuras/figura2_arquitetura_threads.png",
        "Figura 2",
        "Arquitetura de concorrência multithread do Módulo 2 com isolamento por filas atômicas e supervisor Watchdog."
    )
    
    # 3.2 Máquina de Estados (FIGURA 3)
    h3_fsm = doc.add_heading("3.2 – Máquina de Estados Finita (FSM) da Proteção", level=2)
    h3_fsm.runs[0].font.color.rgb = CLR_SECONDARY
    h3_fsm.runs[0].font.name = "Calibri"
    
    p_fsm = doc.add_paragraph()
    p_fsm.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_fsm.paragraph_format.line_spacing = 1.15
    p_fsm.add_run(
        "O núcleo decisório de cada Worker Thread opera como uma Máquina de Estados Finita (FSM - Finite State Machine) determinística. "
        "A máquina transita entre quatro estados operacionais bem definidos:\n\n"
        "• E1 (IDLE / Vigilância): Correntes em níveis nominais (Imax < Ip,51). O acumulador de sobrecorrente permanece zerado.\n"
        "• E2 (PICKUP / Temporização): A corrente supera o limiar 51, dando início à integração numérica da curva de tempo inverso.\n"
        "• E3 (TRIP / Desarme): Ativação confirmada por sobrecarga consumada (integral >= 1.0) ou por sobrecorrente instantânea ANSI 50 (Imax >= Ip,50). Emissão imediata do datagrama de abertura em UDP Broadcast.\n"
        "• E4 (COOLING / Arrefecimento): Se a corrente retornar a níveis seguros antes da consumação do trip, a máquina executa o decaimento térmico linear progressivo do acumulador, evitando falsos disparos subsequentes."
    )
    
    add_styled_figure(
        doc,
        "figuras/figura3_fsm_protecao.png",
        "Figura 3",
        "Máquina de estados finita (FSM) do algoritmo de proteção combinada ANSI 50/51."
    )
    
    # 3.3 Formulação Analítica da Proteção de Sobrecorrente (FIGURA 4)
    h3_1 = doc.add_heading("3.3 – Formulação Analítica da Proteção de Sobrecorrente (IEC 60255)", level=2)
    h3_1.runs[0].font.color.rgb = CLR_SECONDARY
    h3_1.runs[0].font.name = "Calibri"
    
    p_eq_intro = doc.add_paragraph()
    p_eq_intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_eq_intro.paragraph_format.line_spacing = 1.15
    p_eq_intro.add_run(
        "A tomada de decisão de desarme da proteção é dividida em dois algoritmos complementares: "
        "o elemento instantâneo (ANSI 50) e o elemento temporizado com característica de tempo inverso (ANSI 51).\n\n"
        "A) Função ANSI 50 (Sobrecorrente Instantânea):\n"
        "Para cada amostra de medição trifásica recebida, extrai-se a maior corrente eficaz dentre as fases monitoradas:"
    )
    
    # Equação 1
    omml_eq1 = (
        '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        '<m:oMath>'
        '<m:r><m:t>I</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>max</m:t></m:r></m:e><m:sub><m:r><m:t>fase</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t> = max(I</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>A</m:t></m:r></m:e><m:sub><m:r><m:t>RMS</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t>, I</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>B</m:t></m:r></m:e><m:sub><m:r><m:t>RMS</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t>, I</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>C</m:t></m:r></m:e><m:sub><m:r><m:t>RMS</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t>)</m:t></m:r>'
        '</m:oMath>'
        '</m:oMathPara>'
    )
    add_equation_box(doc, omml_eq1, "(1)")
    
    p_eq1_cnd = doc.add_paragraph()
    p_eq1_cnd.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_eq1_cnd.paragraph_format.line_spacing = 1.15
    p_eq1_cnd.add_run(
        "A condição de atuação instantânea é satisfeita de imediato caso a corrente máxima atinja ou supere o pickup instantâneo:"
    )
    
    # Equação 2
    omml_eq2 = (
        '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        '<m:oMath>'
        '<m:r><m:t>I</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>max</m:t></m:r></m:e><m:sub><m:r><m:t>fase</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t> \u2265 I</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>pickup</m:t></m:r></m:e><m:sub><m:r><m:t>50</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t> \u27f9 TRIP_IMEDIATO(ANSI_50)</m:t></m:r>'
        '</m:oMath>'
        '</m:oMathPara>'
    )
    add_equation_box(doc, omml_eq2, "(2)")
    
    p_eq_f51 = doc.add_paragraph()
    p_eq_f51.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_eq_f51.paragraph_format.line_spacing = 1.15
    p_eq_f51.add_run(
        "B) Função ANSI 51 (Sobrecorrente Temporizada com Curvas IEC 60255):\n"
        "Quando a corrente encontra-se no intervalo de sobrecarga (Ip,51 < I < Ip,50), o tempo teórico de atuação t_trip(I) "
        "é regido pela formulação analítica da norma internacional IEC 60255-151:"
    )
    
    # Equação 3
    omml_eq3 = (
        '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        '<m:oMath>'
        '<m:r><m:t>t</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>trip</m:t></m:r></m:e><m:sub><m:r><m:t>(I)</m:t></m:r></m:sub></m:sSub>'
        '<m:r><m:t> = TD \u00b7 </m:t></m:r>'
        '<m:d>'
        '<m:dPr><m:begChr m:val="["/><m:endChr m:val="]"/></m:dPr>'
        '<m:e>'
        '<m:f>'
        '<m:num><m:r><m:t>k</m:t></m:r></m:num>'
        '<m:den>'
        '<m:sSup>'
        '<m:e>'
        '<m:d><m:e><m:f><m:num><m:r><m:t>I</m:t></m:r></m:num><m:den><m:r><m:t>I</m:t></m:r><m:sSub><m:e><m:r><m:t>pickup</m:t></m:r></m:e><m:sub><m:r><m:t>51</m:t></m:r></m:sub></m:sSub></m:den></m:f></m:e></m:d>'
        '</m:e>'
        '<m:sup><m:r><m:t>\u03b1</m:t></m:r></m:sup>'
        '</m:sSup>'
        '<m:r><m:t> - 1</m:t></m:r>'
        '</m:den>'
        '</m:f>'
        '</m:e>'
        '</m:d>'
        '</m:oMath>'
        '</m:oMathPara>'
    )
    add_equation_box(doc, omml_eq3, "(3)")
    
    curvas_headers = ["Tipo da Curva IEC 60255", "Constante k", "Expoente \u03b1", "Aplicação Típica na Subestação"]
    curvas_data = [
        ["Normal Inversa (Standard Inverse)", "0,14", "0,02", "Alimentadores de distribuição urbana e cargas industriais comuns."],
        ["Muito Inversa (Very Inverse)", "13,50", "1,00", "Linhas de transmissão com grande variação de impedância de curto."],
        ["Extremamente Inversa (Extremely Inverse)", "80,00", "2,00", "Proteção de cabos subterrâneos, transformadores de potência e religadores."]
    ]
    create_styled_table(
        doc,
        curvas_headers,
        curvas_data,
        [3200, 1400, 1400, 3600],
        [WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY],
        title="Tabela 3 – Parâmetros Normalizados das Curvas de Sobrecorrente IEC 60255"
    )
    
    add_styled_figure(
        doc,
        "figuras/figura4_curvas_iec60255.png",
        "Figura 4",
        "Curvas características de tempo inverso (IEC 60255) e patamar de desarme instantâneo ANSI 50 (TD = 0.5)."
    )
    
    # 3.4 Acumulador Térmico
    h3_2 = doc.add_heading("3.4 – Método de Integração Numérica por Acumulador Térmico", level=2)
    h3_2.runs[0].font.color.rgb = CLR_SECONDARY
    h3_2.runs[0].font.name = "Calibri"
    
    p_integ_desc = doc.add_paragraph()
    p_integ_desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_integ_desc.paragraph_format.line_spacing = 1.15
    p_integ_desc.add_run(
        "Em regime dinâmico de tempo real, a corrente varia continuamente. A cada novo pacote recebido no instante t, "
        "com intervalo decorrido delta_t em relação à medição precedente, o acumulador discreto de sobrecorrente é incrementado:"
    )
    
    # Equação 4
    omml_eq4 = (
        '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        '<m:oMath>'
        '<m:r><m:t>Acumulador(t + \u0394t) = Acumulador(t) + </m:t></m:r>'
        '<m:f>'
        '<m:num><m:r><m:t>\u0394t</m:t></m:r></m:num>'
        '<m:den>'
        '<m:r><m:t>t</m:t></m:r>'
        '<m:sSub><m:e><m:r><m:t>trip</m:t></m:r></m:e><m:sub><m:r><m:t>(I)</m:t></m:r></m:sub></m:sSub>'
        '</m:den>'
        '</m:f>'
        '</m:oMath>'
        '</m:oMathPara>'
    )
    add_equation_box(doc, omml_eq4, "(4)")
    
    p_eq5_cnd = doc.add_paragraph()
    p_eq5_cnd.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_eq5_cnd.paragraph_format.line_spacing = 1.15
    p_eq5_cnd.add_run(
        "O disparo do relé (TRIP da função 51) é consumado no momento exato em que a integral atinge a unidade (100% da curva):\n\n"
        "        Acumulador >= 1,0  \u27f9  TRIP_TEMPORIZADO(ANSI_51)\n\n"
        "Caso a corrente reduza para níveis inferiores a Ip,51 antes do limiar unitário, o acumulador realiza o arrefecimento térmico (cooling):"
    )
    
    # Equação 5
    omml_eq5 = (
        '<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">'
        '<m:oMath>'
        '<m:r><m:t>Acumulador(t + \u0394t) = max</m:t></m:r>'
        '<m:d>'
        '<m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>'
        '<m:e>'
        '<m:r><m:t>0 ,  Acumulador(t) - </m:t></m:r>'
        '<m:f>'
        '<m:num><m:r><m:t>\u0394t</m:t></m:r></m:num>'
        '<m:den><m:r><m:t>T</m:t></m:r><m:sSub><m:e><m:r><m:t>cooling</m:t></m:r></m:e><m:sub><m:r><m:t>reset</m:t></m:r></m:sub></m:sSub></m:den>'
        '</m:f>'
        '</m:e>'
        '</m:d>'
        '</m:oMath>'
        '</m:oMathPara>'
    )
    add_equation_box(doc, omml_eq5, "(5)")
    
    # 3.5 Diagrama de Sequência e STR (FIGURA 5)
    h3_seq = doc.add_heading("3.5 – Diagrama de Sequência e Orçamento Temporal (STR)", level=2)
    h3_seq.runs[0].font.color.rgb = CLR_SECONDARY
    h3_seq.runs[0].font.name = "Calibri"
    
    p_seq = doc.add_paragraph()
    p_seq.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_seq.paragraph_format.line_spacing = 1.15
    p_seq.add_run(
        "A especificação temporal de sistemas em tempo real rígidos (Hard Real-Time) exige a verificação determinística "
        "do caminho crítico de execução. Na ocorrência de uma falta franca (ANSI 50), o tempo decorrido desde a chegada do "
        "pacote UDP no socket até o despacho efetivo da ordem de TRIP em broadcast deve ser inferior a 10 ms. "
        "A Figura 5 apresenta a cronologia detalhada das fases de execução, comprovando um tempo de processamento "
        "total de apenas 2,6 ms, garantindo ampla margem de segurança temporal para a comutação física do Módulo 6."
    )
    
    add_styled_figure(
        doc,
        "figuras/figura5_sequencia_str.png",
        "Figura 5",
        "Cronograma de sequência temporal demonstrando latência determinística de 2,6 ms (<< 10,0 ms)."
    )
    
    doc.add_page_break()
    
    # =========================================================================
    # SEÇÃO 4 - ESPECIFICAÇÃO DE DADOS E TESTES
    # =========================================================================
    h4 = doc.add_heading("4 – Especificação dos Pacotes de Dados e Plano de Testes", level=1)
    h4.runs[0].font.color.rgb = CLR_PRIMARY
    h4.runs[0].font.name = "Calibri"
    
    h4_1 = doc.add_heading("4.1 – Especificação dos Pacotes JSON de Comunicação", level=2)
    h4_1.runs[0].font.color.rgb = CLR_SECONDARY
    h4_1.runs[0].font.name = "Calibri"
    
    p1_headers = ["Campo JSON", "Tipo Primitivo", "Exemplo Típico", "Descrição e Função Técnica na Medição"]
    p1_data = [
        ["idDispositivo", "Inteiro / String", "0 ou \"MU_01\"", "Identificador unívoco do dispositivo / bay (padrão Práticas 2 e 3 do LRI)."],
        ["numPacote", "Inteiro", "1042", "Contador sequencial incremental de pacotes transmitidos pelo Módulo 1."],
        ["Ia", "Float / Inteiro", "14.85", "Corrente eficaz (RMS) da Fase A em Amperes medida pelo sensor."],
        ["Ib", "Float / Inteiro", "15.12", "Corrente eficaz (RMS) da Fase B em Amperes medida pelo sensor."],
        ["Ic", "Float / Inteiro", "14.90", "Corrente eficaz (RMS) da Fase C em Amperes medida pelo sensor."]
    ]
    create_styled_table(
        doc,
        p1_headers,
        p1_data,
        [1600, 1600, 1800, 4600],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY],
        title="Tabela 4 – Estrutura do Pacote de Medição (Módulo 1 \u2192 Módulo 2)"
    )
    
    p2_headers = ["Campo JSON", "Tipo Primitivo", "Exemplo Típico", "Finalidade Operacional e Destinatário"]
    p2_data = [
        ["origem", "String", "\"MODULO_2\"", "Identificação do remetente de proteção para a rede."],
        ["evento", "String", "\"TRIP\"", "Sinalização mandatória de contingência de falta."],
        ["id_mu", "String", "\"MU_01\"", "Identifica o alimentador e ativo elétrico que sofreu a falta."],
        ["tipo_protecao", "String", "\"ANSI_50\"", "Função que comandou o desarme: 'ANSI_50' ou 'ANSI_51'."],
        ["comando", "String", "\"ABRIR\"", "Comando direto para o Módulo 6 desarmar o relé físico."],
        ["fase", "String", "\"A\"", "Fase elétrica em que se constatou a sobrecorrente de falta."],
        ["corrente_rms", "Float", "68.40", "Corrente eficaz medida no instante exato do disparo (Amperes)."],
        ["timestamp", "Float", "1730219400.540", "Timestamp de emissão para registro no supervisório (Módulo 3)."]
    ]
    create_styled_table(
        doc,
        p2_headers,
        p2_data,
        [1600, 1500, 1700, 4800],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY],
        title="Tabela 5 – Estrutura do Pacote UDP Broadcast de TRIP (Módulo 2 \u2192 Módulos 6 e 3)"
    )
    
    h4_2 = doc.add_heading("4.2 – Plano de Testes, Validação e Demonstração", level=2)
    h4_2.runs[0].font.color.rgb = CLR_SECONDARY
    h4_2.runs[0].font.name = "Calibri"
    
    test_headers = ["Caso de Teste", "Estímulo Injetado pelo Mock", "Critério de Aceitação / Resposta do Módulo 2", "Evidência Registrada"]
    test_data = [
        ["CT-01: Regime Permanente", "Gera fluxo a 100 ms com correntes nominais de 12 A (abaixo de Ip,51).", "Criação da thread de MU; nenhum pacote de TRIP; estado MONITORANDO estável.", "Logs contínuos de heartbeat e monitoramento verde no console."],
        ["CT-02: Curto ANSI 50", "Injeta degrau de corrente de 85 A (acima de Ip,50 = 50 A) a 1 ms.", "Emissão de pacote de TRIP com comando 'ABRIR' e tipo 'ANSI_50' em < 5 ms.", "Mock do Módulo 6 captura datagrama de TRIP e confirma abertura física."],
        ["CT-03: Sobrecarga ANSI 51", "Aplica corrente contínua de 25 A (Ip,51 = 15 A, TD = 0,5, Normal Inversa).", "Acúmulo térmico discreto e emissão de TRIP temporizado no tempo de curva IEC.", "Tempo decorrido coincide com a equação teórica calculada da IEC 60255."],
        ["CT-04: Timeout Watchdog", "Interrompe abruptamente o fluxo de pacotes da MU_01 por 3,5 segundos.", "Watchdog detecta inatividade > 3,0 s, encerra a thread da MU_01 e libera memória.", "Log explícito: 'MU_01 desconectada por inatividade. Thread finalizada.'"]
    ]
    create_styled_table(
        doc,
        test_headers,
        test_data,
        [1800, 2600, 2800, 2400],
        [WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.LEFT],
        title="Tabela 6 – Matriz de Ensaios de Validação e Demonstração Funcional"
    )
    
    add_callout(
        doc,
        "A arquitetura proposta foi desenhada para operação 100% desacoplada: durante os ensaios de desenvolvimento, "
        "o Módulo 2 é validado com os mocks internos na mesma máquina física; no dia da integração final da turma, "
        "basta direcionar as portas IP para a rede Ethernet do laboratório, garantindo interoperabilidade imediata com os hardwares reais.",
        title="DIRETRIZ DE ENGENHARIA DE INTEGRAÇÃO"
    )
    
    # =========================================================================
    # SEÇÃO 5 - CONCLUSÃO
    # =========================================================================
    h5 = doc.add_heading("5 – Conclusão", level=1)
    h5.runs[0].font.color.rgb = CLR_PRIMARY
    h5.runs[0].font.name = "Calibri"
    
    p_concl = doc.add_paragraph()
    p_concl.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_concl.paragraph_format.line_spacing = 1.15
    p_concl.add_run(
        "A modelagem descrita neste documento atende integralmente aos critérios técnicos e requisitos de engenharia "
        "estabelecidos para o Módulo 2 na disciplina de Sistemas em Tempo Real. O alinhamento das normas de proteção de potência "
        "(normas ANSI/IEEE e IEC 60255) às melhores práticas de desenvolvimento concorrente em C# .NET proporciona determinismo "
        "temporal com latência de atuação inferior a 3 ms, ampla robustez frente a oscilações de tráfego de rede e total conformidade "
        "com a infraestrutura de subestações inteligentes prevista no laboratório."
    )
    
    output_filename = "Relatorio_Tecnico_Modulo2_Protecao_ANSI.docx"
    try:
        doc.save(output_filename)
        print(f"Documento '{output_filename}' gerado com sucesso!")
    except PermissionError:
        fallback_filename = "Relatorio_Tecnico_Modulo2_Protecao_ANSI_Atualizado.docx"
        doc.save(fallback_filename)
        print(f"Aviso: '{output_filename}' está aberto no Word. O relatório atualizado foi salvo como '{fallback_filename}'!")

if __name__ == "__main__":
    generate_report()
