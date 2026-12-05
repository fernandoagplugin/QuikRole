import base64
import time
from pathlib import Path
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="QuickRolê!",
    page_icon="🚗",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# --- PALETA DE CORES DO LOGO ---
AZUL_ESCURO = "#002F6C"
AZUL_AGUA = "#1BBDF3"
OURO_ESTRADA = "#F59E0B"
BRANCO = "#FFFFFF"
CINZA_TEXTO = "rgba(0, 0, 0, 0.78)"

# Opcional: coloque o arquivo do logo no repo (ex: "logo_quickrole.png")
LOGO_PATH = Path("logo_quickrole.png")

# Parâmetro padrão realista: média de carro Flex na estrada (R$/km)
CUSTO_KM_FLEX = 0.52

# Inicialização de estado
if "pessoas" not in st.session_state:
    st.session_state.pessoas = 2
if "tempo_max" not in st.session_state:
    st.session_state.tempo_max = 3.0
if "orcamento_max" not in st.session_state:
    st.session_state.orcamento_max = 300
if "destino_ativo" not in st.session_state:
    st.session_state.destino_ativo = None
if "abertura_vista" not in st.session_state:
    st.session_state.abertura_vista = False


def render_splash_exclusiva():
    logo_html = ""
    if LOGO_PATH.exists():
        b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("utf-8")
        mime = "image/png" if LOGO_PATH.suffix.lower() == ".png" else "image/jpeg"
        logo_html = (
            f"<img src='data:{mime};base64,{b64}' alt='QuickRolê!' "
            "style='max-width: 240px; width: 68%; height: auto; border-radius: 18px;' />"
        )
    else:
        logo_html = f"""
        <svg width="130" height="130" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg">
            <circle cx="60" cy="60" r="54" fill="#EFF8FF" stroke="{AZUL_AGUA}" stroke-width="2.5" stroke-dasharray="6 6"/>
            <path d="M60 18C41.2223 18 26 33.2223 26 52C26 75.5 60 102 60 102C60 102 94 75.5 94 52C94 33.2223 78.7777 18 60 18Z" fill="{AZUL_ESCURO}"/>
            <circle cx="60" cy="51" r="14" fill="{AZUL_AGUA}"/>
            <path d="M16 78C38 66 78 58 102 36" stroke="{OURO_ESTRADA}" stroke-width="6" stroke-linecap="round"/>
            <path d="M90 34L104 35L101 49" stroke="{OURO_ESTRADA}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
        """

    st.markdown(
        f"""
        <style>
        [data-testid="collapsedControl"], #MainMenu, footer, header {{display: none !important;}}
        .block-container {{
            padding: 0 !important;
            max-width: 100% !important;
        }}
        @keyframes qrLogoPop {{
            0% {{ opacity: 0; transform: translateY(22px) scale(0.85); }}
            55% {{ opacity: 1; transform: translateY(0px) scale(1.04); }}
            100% {{ opacity: 1; transform: translateY(0px) scale(1); }}
        }}
        @keyframes qrTextSlide {{
            0% {{ opacity: 0; transform: translateY(12px); }}
            40% {{ opacity: 0; transform: translateY(12px); }}
            100% {{ opacity: 1; transform: translateY(0px); }}
        }}
        @keyframes qrRoadBar {{
            0% {{ width: 0%; }}
            100% {{ width: 100%; }}
        }}
        .qr-splash-screen {{
            min-height: 92vh;
            width: 100%;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            text-align: center;
            background: radial-gradient(circle at center, #FFFFFF 0%, #F0F9FF 75%, #E0F2FE 100%);
            padding: 24px;
            box-sizing: border-box;
        }}
        .qr-logo-anim {{
            animation: qrLogoPop 1.05s cubic-bezier(0.22, 1, 0.36, 1) forwards;
            display: flex;
            justify-content: center;
            align-items: center;
        }}
        .qr-brand-title {{
            margin-top: 16px;
            font-size: 2rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            color: {AZUL_ESCURO};
            animation: qrTextSlide 1.15s ease forwards;
        }}
        .qr-brand-title span {{
            color: {OURO_ESTRADA};
        }}
        .qr-brand-sub {{
            margin-top: 4px;
            font-size: 0.95rem;
            font-weight: 600;
            color: #475569;
            animation: qrTextSlide 1.3s ease forwards;
        }}
        .qr-progress-wrap {{
            width: 160px;
            height: 4px;
            background: rgba(0, 47, 108, 0.12);
            border-radius: 999px;
            overflow: hidden;
            margin-top: 22px;
        }}
        .qr-progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, {AZUL_ESCURO}, {AZUL_AGUA}, {OURO_ESTRADA});
            animation: qrRoadBar 1.8s ease-out forwards;
        }}
        </style>
        <div class="qr-splash-screen">
            <div class="qr-logo-anim">{logo_html}</div>
            <div class="qr-brand-title">QUICK<span>ROLÊ!</span></div>
            <div class="qr-brand-sub">Bate-Volta sem Perrengue</div>
            <div class="qr-progress-wrap"><div class="qr-progress-fill"></div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# TELA DE ABERTURA EXCLUSIVA (NADA ABAIXO É RENDERIZADO ENQUANTO ELA RODA)
# ==============================================================================
if not st.session_state.abertura_vista:
    render_splash_exclusiva()
    time.sleep(1.9)
    st.session_state.abertura_vista = True
    st.rerun()

# CSS Mobile-First + Cores do Logo + Trava contra seleção/cópia casual
st.markdown(
    f"""
    <style>
    .block-container {{
        padding-top: 1.1rem !important;
        padding-bottom: 2.8rem !important;
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
        max-width: 540px !important;
    }}
    [data-testid="collapsedControl"] {{display: none;}}
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}

    /* Trava de seleção de texto e toque longo (mobile/desktop) */
    body, .stApp, .stMarkdown, p, h1, h2, h3, h4, li, span, div {{
        -webkit-user-select: none !important;
        -moz-user-select: none !important;
        -ms-user-select: none !important;
        user-select: none !important;
        -webkit-touch-callout: none !important;
    }}

    /* Badge de Vibe em Azul Água com fonte branca */
    .badge-vibe {{
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 999px;
        background-color: {AZUL_AGUA} !important;
        color: {BRANCO} !important;
        margin-bottom: 4px;
    }}

    /* Botões secundários (topo e cards) em Azul Água com fonte branca */
    div[data-testid="stVerticalBlock"] button[kind="secondary"] {{
        background-color: {AZUL_AGUA} !important;
        color: {BRANCO} !important;
        border: none !important;
        font-weight: 600 !important;
    }}
    div[data-testid="stVerticalBlock"] button[kind="secondary"]:hover {{
        background-color: #18a9d9 !important;
        color: {BRANCO} !important;
    }}

    /* Botão primário (rodapé) em Azul Escuro com fonte branca */
    div.stButton > button[kind="primary"] {{
        background-color: {AZUL_ESCURO} !important;
        color: {BRANCO} !important;
        border: none !important;
        font-weight: 600 !important;
    }}
    div.stButton > button[kind="primary"]:hover {{
        background-color: #002151 !important;
        color: {BRANCO} !important;
    }}

    .kpi-row {{
        display: flex;
        justify-content: space-between;
        gap: 8px;
        margin: 10px 0 10px 0;
    }}
    .kpi-box {{
        flex: 1;
        background-color: rgba(128, 128, 128, 0.08);
        border-radius: 10px;
        padding: 8px 6px;
        text-align: center;
    }}
    .kpi-label {{
        font-size: 0.72rem;
        opacity: 0.75;
        margin-bottom: 2px;
    }}
    .kpi-value {{
        font-size: 1.02rem;
        font-weight: 700;
    }}

    [data-testid="stMetricLabel"] {{
        color: {CINZA_TEXTO};
        font-size: 0.8rem;
    }}
    [data-testid="stMetricValue"] {{
