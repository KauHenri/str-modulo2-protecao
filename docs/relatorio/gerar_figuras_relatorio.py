# -*- coding: utf-8 -*-
"""
Gerador de Diagramas e Gráficos Técnicos de Engenharia para o Módulo 2
Versão 5.0 - Fontes Ampliadas, Layout Editorial de Alta Legibilidade e Zero Sobreposições
Subestação Inteligente IEC 61850 / STR - FEELT / UFU
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

os.makedirs('figuras', exist_ok=True)

# Paleta Editorial de Engenharia
CLR_PRIMARY = "#1B365D"     # Azul Marinho Escuro
CLR_SECONDARY = "#2C3E50"   # Cinza Petróleo
CLR_ACCENT = "#2980B9"      # Azul Claro
CLR_ALERT = "#C0392B"       # Vermelho Trip / Falta
CLR_WARN = "#D35400"        # Laranja Pickup
CLR_SUCCESS = "#27AE60"     # Verde Operação Normal
CLR_BODY = "#2D3436"        # Cinza Carvão Legível
CLR_BG = "#F8FAFC"          # Fundo Suave
CLR_BOX_BG = "#FFFFFF"

# Ajustes padrão do Módulo 2 (config_mus.json), na escala do Módulo 1 com ESP.
# Usados nas Figuras 4 e 5. Testes de 07/12/2026: ~1 A normal, curto de 4 a 8 A.
PICKUP_F51 = 2.0   # A
PICKUP_F50 = 3.0   # A
CORRENTE_CURTO_EXEMPLO = 6.0   # A (Cenário 2 / CT-02)

# =============================================================================
# FIGURA 1: TOPOLOGIA DE REDE DA SUBESTAÇÃO (IEC 61850)
# =============================================================================
def gerar_figura1_topologia():
    fig, ax = plt.subplots(figsize=(13.0, 7.4), dpi=300)
    ax.set_facecolor(CLR_BG)
    fig.patch.set_facecolor(CLR_BG)
    ax.set_xlim(0, 128)
    ax.set_ylim(0, 74)
    ax.axis('off')

    # Título Principal (Grande e destacado)
    ax.text(64, 70, "Topologia Distribuída da Subestação Inteligente (Protótipo do Grupo em Rede Wi-Fi)", 
            ha='center', va='center', fontsize=14.5, fontweight='bold', color=CLR_PRIMARY)

    # 1. Merging Units (Módulo 1)
    mu_configs = [
        (4, 45, "Módulo 1 (MU_01)", "Alimentador Bay 01\nTaxa: 50ms / 1ms"),
        (4, 29, "Módulo 1 (MU_02)", "Alimentador Bay 02\nTaxa: 50ms / 1ms"),
        (4, 13, "Módulo 1 (MU_0N)", "Alimentador Bay 0N\nTaxa: 50ms / 1ms")
    ]
    for x, y, t1, t2 in mu_configs:
        rect = patches.FancyBboxPatch((x, y), 22, 12.5, boxstyle="round,pad=0.5", 
                                      linewidth=1.8, edgecolor=CLR_PRIMARY, facecolor=CLR_BOX_BG)
        ax.add_patch(rect)
        ax.text(x + 11, y + 8.2, t1, ha='center', va='center', fontsize=10.5, fontweight='bold', color=CLR_PRIMARY)
        ax.text(x + 11, y + 4.0, t2, ha='center', va='center', fontsize=8.8, color=CLR_SECONDARY)

    # 2. Rede Wi-Fi do laboratório (no lugar do switch Ethernet L3 de uma subestação real)
    # Posicionado de y=9 a 63 (altura 54)
    sw_rect = patches.FancyBboxPatch((37, 9), 25, 54, boxstyle="round,pad=0.5", 
                                     linewidth=2.2, edgecolor=CLR_SECONDARY, facecolor=CLR_SECONDARY)
    ax.add_patch(sw_rect)
    ax.text(49.5, 59.2, "REDE WI-FI", ha='center', va='center', fontsize=11.5, fontweight='bold', color="#FFFFFF")
    ax.text(49.5, 55.2, "(Roteador do Laboratório)", ha='center', va='center', fontsize=9.2, color="#AED6F1")

    # Portas do switch perfeitamente alinhadas com as MUs
    port_ys = [51.25, 35.25, 19.25]
    for i, py in enumerate(port_ys):
        p_box = patches.Rectangle((37.5, py - 2.5), 3.5, 5, facecolor="#1B365D", edgecolor="#AED6F1", lw=1.2)
        ax.add_patch(p_box)
        ax.text(39.25, py, f"P{i+1}", ha='center', va='center', fontsize=8.5, color="#FFFFFF", fontweight='bold')

    # Bullets do Switch posicionados à direita das portas
    sw_bullets = [
        "• Mesma Sub-rede (Broadcast)",
        "• Tráfego UDP Porta 333",
        "• Latência Variável (Jitter)",
        "• Sem overhead TCP"
    ]
    for b_idx, bullet in enumerate(sw_bullets):
        ax.text(51.5, 43 - b_idx * 5.0, bullet, ha='center', va='center', fontsize=8.8, color="#EBF5FB")

    # Setas MU -> Switch (100% horizontais e paralelas)
    for i, (mx, my, _, _) in enumerate(mu_configs):
        sy = port_ys[i]
        ax.annotate("", xy=(37.5, sy), xytext=(26, sy),
                    arrowprops=dict(arrowstyle="->", color=CLR_PRIMARY, lw=1.8))
        ax.text(31.5, sy + 1.6, "99/1 · 99/2", ha='center', va='bottom', fontsize=8.5, color=CLR_PRIMARY, fontweight='bold')

    # 3. Módulo 2 (Relé IED)
    m2_rect = patches.FancyBboxPatch((72, 26), 52, 36, boxstyle="round,pad=0.6", 
                                     linewidth=2.2, edgecolor=CLR_ACCENT, facecolor="#EBF5FB")
    ax.add_patch(m2_rect)
    ax.text(98, 57.5, "MÓDULO 2 — RELÉ DIGITAL IED", ha='center', va='center', fontsize=12.5, fontweight='bold', color=CLR_PRIMARY)
    ax.text(98, 53.2, "Sistema de Proteção e Identificação de Curto (STR)", ha='center', va='center', fontsize=9.5, color=CLR_SECONDARY)

    m2_bullets = [
        "• Recepção UDP Socket Multicast/Broadcast (Porta 333)",
        "• Autodescoberta Dinâmica de MUs e Despacho Atômico",
        "• Proteção Instantânea ANSI 50 (Decisão < 5 ms)",
        "• Proteção Temporizada ANSI 51 (Curvas Inversas IEC 60255)",
        "• Watchdog Supervisor com Timeout de 3,0 segundos",
        "• Emissão de Datagrama de TRIP em Broadcast (Porta 333)"
    ]
    for b_idx, bullet in enumerate(m2_bullets):
        ax.text(75, 47.5 - b_idx * 3.7, bullet, ha='left', va='center', fontsize=9.0, color=CLR_BODY)

    # Conexão Switch -> Módulo 2
    ax.annotate("", xy=(72, 44), xytext=(62, 44),
                arrowprops=dict(arrowstyle="->", color=CLR_PRIMARY, lw=2.4))
    ax.text(67, 46.5, "Telemetria\nBroadcast", ha='center', va='bottom', fontsize=9.0, fontweight='bold', color=CLR_PRIMARY)

    # 4. Destinatários de Saída
    # Módulo 6: Atuador
    m6_rect = patches.FancyBboxPatch((68, 4), 26, 14, boxstyle="round,pad=0.5", 
                                     linewidth=2.0, edgecolor=CLR_ALERT, facecolor="#FDEDEC")
    ax.add_patch(m6_rect)
    ax.text(81, 13.5, "Módulo 6: Relé Atuador", ha='center', va='center', fontsize=10.5, fontweight='bold', color=CLR_ALERT)
    ax.text(81, 8.0, "Disjuntor de Potência Físico\nAbertura de Contatos em < 10ms", ha='center', va='center', fontsize=8.8, color=CLR_SECONDARY)

    # Módulo 3: SCADA
    m3_rect = patches.FancyBboxPatch((99, 4), 26, 14, boxstyle="round,pad=0.5", 
                                     linewidth=2.0, edgecolor=CLR_SUCCESS, facecolor="#EAFAF1")
    ax.add_patch(m3_rect)
    ax.text(112, 13.5, "Módulos 3 e 4", ha='center', va='center', fontsize=10.5, fontweight='bold', color=CLR_SUCCESS)
    ax.text(112, 8.0, "SCADA / IHM: Alarmes e SOE\nFiltros: PCT_mod2 = trip", ha='center', va='center', fontsize=8.8, color=CLR_SECONDARY)

    # Setas de Saída limpas
    ax.annotate("", xy=(81, 18), xytext=(81, 26),
                arrowprops=dict(arrowstyle="->", color=CLR_ALERT, lw=2.4, linestyle='--'))
    ax.text(77, 21.8, "TRIP 'ABRIR'", ha='right', va='center', fontsize=9.0, fontweight='bold', color=CLR_ALERT)

    ax.annotate("", xy=(112, 18), xytext=(112, 26),
                arrowprops=dict(arrowstyle="->", color=CLR_SUCCESS, lw=2.2))
    ax.text(115.5, 21.8, "Eventos/Status", ha='left', va='center', fontsize=9.0, fontweight='bold', color=CLR_SUCCESS)

    plt.tight_layout()
    plt.savefig('figuras/figura1_topologia_subestacao.png', dpi=300)
    plt.close()
    print("Figura 1 atualizada com fontes ampliadas.")

# =============================================================================
# FIGURA 2: ARQUITETURA DE THREADS E CONCORRÊNCIA STR
# =============================================================================
def gerar_figura2_arquitetura_threads():
    fig, ax = plt.subplots(figsize=(13.0, 7.4), dpi=300)
    ax.set_facecolor(CLR_BG)
    fig.patch.set_facecolor(CLR_BG)
    ax.set_xlim(0, 128)
    ax.set_ylim(0, 74)
    ax.axis('off')

    ax.text(64, 70, "Arquitetura Concorrente de Software em Tempo Real (Módulo 2)", 
            ha='center', va='center', fontsize=14.5, fontweight='bold', color=CLR_PRIMARY)

    def draw_card(x, y, w, h, t1, t2, border_color, bg_color, t1_color=None):
        t1_col = t1_color if t1_color else border_color
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5", 
                                      linewidth=1.8, edgecolor=border_color, facecolor=bg_color)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h*0.70, t1, ha='center', va='center', fontsize=10.5, fontweight='bold', color=t1_col)
        ax.text(x + w/2, y + h*0.32, t2, ha='center', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # 1. Thread Receptora UDP (x: 4 a 26)
    draw_card(4, 36, 22, 26, "Thread Receptora UDP", 
              "Socket UdpClient Bind\nPortas :5000 / :5001\nRecepção Não-Bloqueante\nDespachante Atômico", 
              CLR_PRIMARY, "#EBF5FB")

    # 2. Watchdog Supervisor (x: 4 a 26)
    draw_card(4, 8, 22, 20, "Watchdog Supervisor", 
              "Thread em Background\nVarredura Periódica (500ms)\nTimeout = 3,0 segundos\nExpurgo de MUs Inativas", 
              "#8E44AD", "#F5EEF8")

    # 3. Filas FIFO Dedicadas por MU (x: 34 a 53)
    queue_ys = [50, 35, 20]
    for i, qy in enumerate(queue_ys):
        tag = f"MU_0{i+1}" if i < 2 else "MU_0N"
        draw_card(34, qy, 19, 12, f"Fila FIFO {tag}", "BlockingQueue<Pacote>\nThread-Safe / Lock-Free", CLR_WARN, "#FEF9E7")

    # 4. Worker Threads Dedicadas por MU (x: 64 a 90)
    for i, qy in enumerate(queue_ys):
        tag = f"MU_0{i+1}" if i < 2 else "MU_0N"
        draw_card(64, qy, 26, 12, f"Worker Thread {tag}", "Instância de Proteção ANSI 50/51\nAcumulador Térmico Dedicado", CLR_SUCCESS, "#EAFAF1")

    # 5. Dispatcher de TRIP (x: 99 a 124)
    rect_disp = patches.FancyBboxPatch((99, 20), 25, 42, boxstyle="round,pad=0.5", 
                                       linewidth=1.8, edgecolor=CLR_ALERT, facecolor="#FDEDEC")
    ax.add_patch(rect_disp)
    ax.text(111.5, 55, "Dispatcher de TRIP", ha='center', va='center', fontsize=11.5, fontweight='bold', color=CLR_ALERT)
    
    disp_bullets = [
        "• Emissão UDP Broadcast",
        "• Porta de Destino :5002",
        "• Payload JSON de Falta",
        "• Comando Explícito 'ABRIR'",
        "• Latência Total < 2,6 ms"
    ]
    for d_idx, bullet in enumerate(disp_bullets):
        ax.text(102, 46 - d_idx * 4.6, bullet, ha='left', va='center', fontsize=8.8, color=CLR_BODY)

    # Setas: Receptora -> Filas FIFO (Gap de 8 unidades, x: 26 a 34)
    for qy in queue_ys:
        ax.annotate("", xy=(34, qy + 6.0), xytext=(26, 49.0),
                    arrowprops=dict(arrowstyle="->", color=CLR_PRIMARY, lw=1.8))
    ax.text(30, 56.5, "Despacho", ha='center', va='bottom', fontsize=8.5, color=CLR_PRIMARY, fontweight='bold')

    # Setas: Filas FIFO -> Worker Threads (Gap de 11 unidades, x: 53 a 64)
    for qy in queue_ys:
        ax.annotate("", xy=(64, qy + 6.0), xytext=(53, qy + 6.0),
                    arrowprops=dict(arrowstyle="->", color=CLR_WARN, lw=1.8))
        ax.text(58.5, qy + 7.5, "Consome", ha='center', va='bottom', fontsize=8.2, color=CLR_WARN, fontweight='bold')

    # Setas: Worker Threads -> Dispatcher de TRIP (Gap de 9 unidades, x: 90 a 99)
    for qy in queue_ys:
        ax.annotate("", xy=(99, qy + 6.0), xytext=(90, qy + 6.0),
                    arrowprops=dict(arrowstyle="->", color=CLR_ALERT, lw=1.8, linestyle='--'))
        ax.text(94.5, qy + 7.5, "TRIP", ha='center', va='bottom', fontsize=8.5, color=CLR_ALERT, fontweight='bold')

    # Conexões diretas e elegantes do Watchdog
    # Barramento horizontal em y=12 de x=26 até x=77
    ax.plot([26, 77], [12, 12], color="#8E44AD", lw=2.0, linestyle="--")

    # Ramo 1: Seta vertical para o fundo da Fila FIFO
    ax.annotate("", xy=(43.5, 20), xytext=(43.5, 12),
                arrowprops=dict(arrowstyle="->", color="#8E44AD", lw=2.0))
    ax.text(44.5, 16, "Libera Fila", ha="left", va="center", fontsize=8.2, fontweight="bold", color="#8E44AD")

    # Ramo 2: Seta vertical para o fundo da Worker Thread
    ax.annotate("", xy=(77, 20), xytext=(77, 12),
                arrowprops=dict(arrowstyle="->", color="#8E44AD", lw=2.0))
    ax.text(78, 16, "Encerra Thread (Join)", ha="left", va="center", fontsize=8.2, fontweight="bold", color="#8E44AD")

    # Caixa de legenda explicativa centralizada sob o barramento
    ax.text(60, 5.5, "Expurgo por Inatividade: Cancela Thread e Desaloca Recursos de Qualquer MU (> 3,0s)", 
            ha="center", va="center", fontsize=8.5, color="#8E44AD", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#F5EEF8", edgecolor="#8E44AD", lw=1.0))

    plt.tight_layout()
    plt.savefig('figuras/figura2_arquitetura_threads.png', dpi=300)
    plt.close()
    print("Figura 2 atualizada com fontes ampliadas.")

# =============================================================================
# FIGURA 3: MÁQUINA DE ESTADOS FINITA (FSM)
# =============================================================================
def gerar_figura3_fsm():
    fig, ax = plt.subplots(figsize=(13.0, 7.4), dpi=300)
    ax.set_facecolor(CLR_BG)
    fig.patch.set_facecolor(CLR_BG)
    ax.set_xlim(0, 128)
    ax.set_ylim(0, 74)
    ax.axis('off')

    ax.text(64, 70, "Máquina de Estados Finita (FSM) das Funções de Proteção ANSI 50/51", 
            ha='center', va='center', fontsize=14.5, fontweight='bold', color=CLR_PRIMARY)

    def draw_state(x, y, w, h, title, desc, border, bg):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5", 
                                      linewidth=2.0, edgecolor=border, facecolor=bg)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h*0.68, title, ha='center', va='center', fontsize=10.5, fontweight='bold', color=border)
        ax.text(x + w/2, y + h*0.32, desc, ha='center', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # Disposição dos estados
    # E1: Topo Esquerda (x = 6 a 34)
    draw_state(6, 36, 28, 18, "E1: IDLE / VIGILÂNCIA", "Regime Normal Permanente\nImax < Ip,51 | Acumulador = 0", CLR_SUCCESS, "#EAFAF1")

    # E2: Topo Centro (x = 50 a 78)
    draw_state(50, 36, 28, 18, "E2: PICKUP / TEMPO", "Sobrecarga (ANSI 51)\nIp,51 <= Imax < Ip,50\nIntegrando Curva IEC", CLR_WARN, "#FEF9E7")

    # E3: Topo Direita (x = 94 a 122)
    draw_state(94, 36, 28, 18, "E3: TRIP / DESARME", "Disparo Efetivo Realizado\nOrdem 'ABRIR' em Broadcast\nBloqueio de Religamento", CLR_ALERT, "#FDEDEC")

    # E4: Linha de Baixo (Centro, x = 50 a 78)
    draw_state(50, 7, 28, 18, "E4: COOLING / RESET", "Arrefecimento Térmico\nImax normalizou antes do trip\nDecaimento linear até zero", "#2980B9", "#EBF5FB")

    # 1. E1 -> E2 (Pickup ANSI 51)
    ax.annotate("", xy=(50, 45), xytext=(34, 45),
                arrowprops=dict(arrowstyle="->", color=CLR_WARN, lw=2.2))
    ax.text(42, 47.5, "Imax >= Ip,51\n(Sobrecarga)", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color=CLR_WARN)

    # 2. E2 -> E3 (Trip ANSI 51)
    ax.annotate("", xy=(94, 45), xytext=(78, 45),
                arrowprops=dict(arrowstyle="->", color=CLR_ALERT, lw=2.2))
    ax.text(86, 47.5, "Acumulador >= 1,0\n(Tempo IEC)", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color=CLR_ALERT)

    # 3. E1 -> E3 (Trip Instantâneo ANSI 50 DIRETO - Arco superior)
    ax.annotate("", xy=(102, 54), xytext=(26, 54),
                arrowprops=dict(arrowstyle="->", color=CLR_ALERT, lw=2.4, linestyle='--', connectionstyle="arc3,rad=-0.32"))
    ax.text(64, 64.0, "ANSI 50 Direto: Imax >= Ip,50 (Falta Franca Instantânea, t < 5 ms)", 
            ha='center', va='center', fontsize=9.2, fontweight='bold', color=CLR_ALERT,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#FDEDEC", edgecolor=CLR_ALERT, lw=0.9))

    # 4. E2 -> E4 (Normalizou antes do trip - Seta vertical)
    ax.annotate("", xy=(64, 25), xytext=(64, 36),
                arrowprops=dict(arrowstyle="->", color="#2980B9", lw=2.2))
    ax.text(66, 30.5, "Imax < Ip,51\n(Cessou sobrecarga)", ha='left', va='center', fontsize=8.5, fontweight='bold', color="#2980B9")

    # 5. E4 -> E1 (Acumulador resfriou totalmente a zero)
    ax.plot([50, 20, 20], [16, 16, 36], color=CLR_SUCCESS, lw=2.2)
    ax.annotate("", xy=(20, 36), xytext=(20, 34), arrowprops=dict(arrowstyle="->", color=CLR_SUCCESS, lw=2.2))
    ax.text(31, 18.5, "Acumulador = 0 (Totalmente Resfriado)", ha='center', va='bottom', fontsize=8.5, fontweight='bold', color=CLR_SUCCESS)

    # 6. E3 -> E1 (Rearme pós-trip)
    ax.plot([108, 108, 12, 12], [36, 3.0, 3.0, 36], color=CLR_SECONDARY, lw=1.8, linestyle=':')
    ax.annotate("", xy=(12, 36), xytext=(12, 34), arrowprops=dict(arrowstyle="->", color=CLR_SECONDARY, lw=1.8))
    ax.text(64, 1.2, "Rearme do Disjuntor / Corrente Extinta / Reset Manual da Proteção", 
            ha='center', va='bottom', fontsize=8.5, fontweight='bold', color=CLR_SECONDARY)

    plt.tight_layout()
    plt.savefig('figuras/figura3_fsm_protecao.png', dpi=300)
    plt.close()
    print("Figura 3 atualizada com fontes ampliadas.")

# =============================================================================
# FIGURA 4: CURVAS DE TEMPO INVERSO IEC 60255 & ANSI 50
# =============================================================================
def gerar_figura4_curvas():
    I_mult = np.linspace(1.05, 20.0, 600)
    td = 0.5

    t_si = td * (0.14 / (I_mult**0.02 - 1.0))
    t_vi = td * (13.5 / (I_mult**1.0 - 1.0))
    t_ei = td * (80.0 / (I_mult**2.0 - 1.0))

    fig, ax = plt.subplots(figsize=(10.5, 6.0), dpi=300)
    ax.set_facecolor(CLR_BG)
    fig.patch.set_facecolor(CLR_BG)

    ax.plot(I_mult, t_si, label='IEC Normal Inversa (SI) — k=0.14, \u03b1=0.02', color='#1B365D', lw=2.5)
    ax.plot(I_mult, t_vi, label='IEC Muito Inversa (VI) — k=13.5, \u03b1=1.0', color='#D35400', lw=2.5, linestyle='--')
    ax.plot(I_mult, t_ei, label='IEC Extremamente Inversa (EI) — k=80.0, \u03b1=2.0', color='#C0392B', lw=2.5, linestyle='-.')

    # ANSI 50 Patamar Instantâneo em Ip,50 / Ip,51 (padrão do config_mus.json: 3 A / 2 A = 1.5x Ip)
    m50 = PICKUP_F50 / PICKUP_F51
    ax.plot([m50, m50], [0.008, td * (0.14 / (m50**0.02 - 1.0))], color='#27AE60', lw=2.2, linestyle=':')
    ax.plot([m50, 20.0], [0.008, 0.008], label='Patamar Instantâneo ANSI 50 (t < 10 ms)', color='#27AE60', lw=2.8)

    ax.annotate(f'Limiar Instantâneo ANSI 50\n(I \u2265 {m50:g}\u00d7Ip \u2192 Disparo < 10 ms)', 
                xy=(m50, 0.008), xytext=(6.5, 0.035),
                arrowprops=dict(arrowstyle="->", color='#27AE60', lw=1.8),
                fontsize=9.8, fontweight='bold', color='#27AE60',
                bbox=dict(boxstyle="round,pad=0.35", facecolor="#EAFAF1", edgecolor='#27AE60', lw=1.2))

    ax.set_yscale('log')
    ax.set_ylim(0.004, 100)
    ax.set_xlim(1, 20)
    ax.set_xlabel('Múltiplo da Corrente de Pickup (I / I_pickup)', fontsize=11.8, fontweight='bold', color='#1B365D')
    ax.set_ylabel('Tempo de Atuação t_trip (segundos)', fontsize=11.8, fontweight='bold', color='#1B365D')
    ax.tick_params(axis='both', which='major', labelsize=10.5)
    ax.set_title('Coordenação de Proteção: Curvas IEC 60255 (ANSI 51) e Instantâneo (ANSI 50) [TD = 0.5]', 
                 fontsize=12.8, fontweight='bold', color='#1B365D', pad=14)
    ax.grid(True, which='both', linestyle=':', alpha=0.6, color='#BDC3C7')
    ax.legend(frameon=True, facecolor='#FFFFFF', edgecolor='#BDC3C7', fontsize=10.0, loc='upper right')

    plt.tight_layout()
    plt.savefig('figuras/figura4_curvas_iec60255.png', dpi=300)
    plt.close()
    print("Figura 4 atualizada com fontes ampliadas.")

# =============================================================================
# FIGURA 5: DIAGRAMA DE SEQUÊNCIA E ORÇAMENTO TEMPORAL (STR)
# =============================================================================
def gerar_figura5_sequencia_str():
    fig, ax = plt.subplots(figsize=(13.0, 7.4), dpi=300)
    ax.set_facecolor(CLR_BG)
    fig.patch.set_facecolor(CLR_BG)
    ax.set_xlim(0, 128)
    ax.set_ylim(0, 74)
    ax.axis('off')

    ax.text(64, 70, "Diagrama de Sequência e Orçamento Temporal de Tempo Real (Latência < 10 ms)", 
            ha='center', va='center', fontsize=14.5, fontweight='bold', color=CLR_PRIMARY)

    lifelines = [
        (18, "Módulo 1\n(Merging Unit)"),
        (46, "Receptora UDP\n(Módulo 2)"),
        (75, "Worker Thread\n(ANSI 50/51)"),
        (106, "Módulo 6\n(Atuador / Relé)")
    ]

    for x, label in lifelines:
        rect = patches.FancyBboxPatch((x-12, 54), 24, 11, boxstyle="round,pad=0.4", 
                                      linewidth=1.6, edgecolor=CLR_PRIMARY, facecolor="#EBF5FB")
        ax.add_patch(rect)
        ax.text(x, 59.5, label, ha='center', va='center', fontsize=9.8, fontweight='bold', color=CLR_PRIMARY)
        ax.plot([x, x], [12, 54], color="#BDC3C7", linestyle="--", lw=1.6)

    # Passos Temporais
    # Passo 1: M1 -> Recv
    ax.annotate("", xy=(46, 47), xytext=(18, 47),
                arrowprops=dict(arrowstyle="->", color=CLR_PRIMARY, lw=2.0))
    ax.text(32, 48.8, f"1. Envio UDP Telemetria (Ia = {CORRENTE_CURTO_EXEMPLO:g} A)", ha='center', va='bottom', fontsize=9.2, fontweight='bold', color=CLR_PRIMARY)
    ax.text(16, 47, "t = 0,0 ms", ha='right', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # Passo 2: Recv -> Worker
    ax.annotate("", xy=(75, 38), xytext=(46, 38),
                arrowprops=dict(arrowstyle="->", color=CLR_WARN, lw=2.0))
    ax.text(60.5, 39.8, "2. Despacho FIFO Atômico", ha='center', va='bottom', fontsize=9.2, fontweight='bold', color=CLR_WARN)
    ax.text(44, 38, "t = 0,8 ms", ha='right', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # Passo 3: Loop Local no Worker
    ax.plot([75, 82, 82, 75], [32.5, 32.5, 26.5, 26.5], color=CLR_ALERT, lw=2.0)
    ax.annotate("", xy=(75, 26.5), xytext=(78.5, 26.5), arrowprops=dict(arrowstyle="->", color=CLR_ALERT, lw=2.0))
    ax.text(84, 29.5, f"3. Verificação ANSI 50 (I \u2265 {PICKUP_F50:g} A)\n    \u2192 Disparo Imediato Confirmado", 
            ha='left', va='center', fontsize=9.0, fontweight='bold', color=CLR_ALERT)
    ax.text(73, 29.5, "t = 1,4 ms", ha='right', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # Passo 4: Worker -> Módulo 6
    ax.annotate("", xy=(106, 20), xytext=(75, 20),
                arrowprops=dict(arrowstyle="->", color=CLR_ALERT, lw=2.2))
    ax.text(90.5, 21.8, "4. UDP Broadcast: TRIP 'ABRIR'", ha='center', va='bottom', fontsize=9.2, fontweight='bold', color=CLR_ALERT)
    ax.text(73, 20, "t = 2,6 ms", ha='right', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # Passo 5: Loop Local no Módulo 6
    ax.plot([106, 112, 112, 106], [16, 16, 12, 12], color=CLR_SUCCESS, lw=2.0)
    ax.annotate("", xy=(106, 12), xytext=(109.5, 12), arrowprops=dict(arrowstyle="->", color=CLR_SUCCESS, lw=2.0))
    ax.text(114, 14, "5. Abertura Física (< 10 ms)", ha='left', va='center', fontsize=8.8, fontweight='bold', color=CLR_SUCCESS)
    ax.text(104, 14, "t = 8,5 ms", ha='right', va='center', fontsize=8.5, color=CLR_SECONDARY)

    # Caixa de Conclusão Temporal no Rodapé
    res_box = patches.FancyBboxPatch((15, 2.5), 98, 6.5, boxstyle="round,pad=0.4", 
                                     linewidth=1.6, edgecolor=CLR_SUCCESS, facecolor="#EAFAF1")
    ax.add_patch(res_box)
    ax.text(64, 5.75, "Orçamento Temporal STR Atendido com Folga: Latência de Proteção = 2,6 ms  <<  Limite Crítico de 10,0 ms", 
            ha='center', va='center', fontsize=9.8, fontweight='bold', color=CLR_SUCCESS)

    plt.tight_layout()
    plt.savefig('figuras/figura5_sequencia_str.png', dpi=300)
    plt.close()
    print("Figura 5 atualizada com fontes ampliadas.")

if __name__ == "__main__":
    # Uso: python gerar_figuras_relatorio.py        -> gera as 5 figuras
    #      python gerar_figuras_relatorio.py 4 5    -> gera só as figuras 4 e 5
    # A figura 1 foi sincronizada com o relatório em 08/12 (rede Wi-Fi, porta 333, Módulos 3 e 4).
    # A figura 2 do relatório foi editada depois deste script: não a regere.
    import sys
    geradores = {"1": gerar_figura1_topologia, "2": gerar_figura2_arquitetura_threads,
                 "3": gerar_figura3_fsm, "4": gerar_figura4_curvas, "5": gerar_figura5_sequencia_str}
    for n in (sys.argv[1:] or sorted(geradores)):
        geradores[n]()
    print("Figuras geradas e salvas em 'figuras/'.")
