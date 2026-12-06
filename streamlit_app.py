import base64
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# --- PALETA DE CORES DO LOGO ---
AZUL_ESCURO = "#002F6C"
AZUL_AGUA = "#1BBDF3"
OURO_ESTRADA = "#F59E0B"
BRANCO = "#FFFFFF"
CINZA_TEXTO = "rgba(0, 0, 0, 0.78)"

# Referência padrão do app para visualização e cálculo estimado: São Paulo capital
ORIGEM_SP_LAT = -23.5505
ORIGEM_SP_LON = -46.6333
ORIGEM_SP_LABEL = "São Paulo, SP"

# Tempo da abertura em segundos
DURACAO_ABERTURA = 4.0

# Opcional: coloque o arquivo do logo no repo (ex: "logo_quikrole.png" ou "logo_quickrole.png")
LOGO_CANDIDATES = [Path("logo_quikrole.png"), Path("logo_quickrole.png")]
LOGO_PATH = next((p for p in LOGO_CANDIDATES if p.exists()), LOGO_CANDIDATES[0])

st.set_page_config(
    page_title="QUIKROLÊ SP",
    page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else "🧭",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Parâmetro padrão realista: média de carro Flex na estrada (R$/km)
CUSTO_KM_FLEX = 0.52

# Inicialização de estado
if "pessoas" not in st.session_state:
    st.session_state.pessoas = 2
if "distancia_max" not in st.session_state:
    st.session_state.distancia_max = 220
if "tempo_max" not in st.session_state:
    st.session_state.tempo_max = 3.5
if "orcamento_max" not in st.session_state:
    st.session_state.orcamento_max = 450
if "destino_ativo" not in st.session_state:
    st.session_state.destino_ativo = None
if "abertura_vista" not in st.session_state:
    st.session_state.abertura_vista = False
if "user_lat" not in st.session_state:
    st.session_state.user_lat = None
if "user_lon" not in st.session_state:
    st.session_state.user_lon = None
if "mostrar_escolha_rota" not in st.session_state:
    st.session_state.mostrar_escolha_rota = False
if "filtro_aberto" not in st.session_state:
    st.session_state.filtro_aberto = False


def obter_mini_logo_html(tamanho_px=28):
    if LOGO_PATH.exists():
        b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("utf-8")
        mime = "image/png" if LOGO_PATH.suffix.lower() == ".png" else "image/jpeg"
        return (
            f"<img src='data:{mime};base64,{b64}' alt='QUIKROLÊ SP' "
            f"style='width:{tamanho_px}px; height:{tamanho_px}px; object-fit:cover; "
            f"border-radius:7px; vertical-align:middle; display:inline-block;' />"
        )

    return (
        f"<svg width='{tamanho_px}' height='{tamanho_px}' viewBox='0 0 120 120' "
        "fill='none' xmlns='http://www.w3.org/2000/svg' "
        "style='vertical-align:middle; display:inline-block;'>"
        f"<circle cx='60' cy='60' r='54' fill='#EFF8FF' stroke='{AZUL_AGUA}' stroke-width='5'/>"
        f"<path d='M60 20C42.3269 20 28 34.3269 28 52C28 74.2 60 100 60 100C60 100 92 74.2 92 52C92 34.3269 77.6731 20 60 20Z' fill='{AZUL_ESCURO}'/>"
        f"<circle cx='60' cy='51' r='13' fill='{AZUL_AGUA}'/>"
        f"<path d='M20 77C40 66 76 58 99 38' stroke='{OURO_ESTRADA}' stroke-width='7' stroke-linecap='round'/>"
        "</svg>"
    )


def render_splash_exclusiva():
    if LOGO_PATH.exists():
        b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("utf-8")
        mime = "image/png" if LOGO_PATH.suffix.lower() == ".png" else "image/jpeg"
        logo_html = (
            f"<img src='data:{mime};base64,{b64}' alt='QUIKROLÊ SP' "
            "style='max-width: 220px; width: 68%; height: auto; border-radius: 18px;' />"
        )
    else:
        logo_html = (
            f"<svg width='128' height='128' viewBox='0 0 120 120' fill='none' xmlns='http://www.w3.org/2000/svg'>"
            f"<circle cx='60' cy='60' r='54' fill='#EFF8FF' stroke='{AZUL_AGUA}' stroke-width='2.5' stroke-dasharray='6 6'/>"
            f"<path d='M60 18C41.2223 18 26 33.2223 26 52C26 75.5 60 102 60 102C60 102 94 75.5 94 52C94 33.2223 78.7777 18 60 18Z' fill='{AZUL_ESCURO}'/>"
            f"<circle cx='60' cy='51' r='14' fill='{AZUL_AGUA}'/>"
            f"<path d='M16 78C38 66 78 58 102 36' stroke='{OURO_ESTRADA}' stroke-width='6' stroke-linecap='round'/>"
            f"<path d='M90 34L104 35L101 49' stroke='{OURO_ESTRADA}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>"
            f"</svg>"
        )

    st.markdown(
        '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">',
        unsafe_allow_html=True,
    )

    splash_html = "\n".join([
        "<style>",
        "[data-testid='collapsedControl'], #MainMenu, footer, header {display: none !important;}",
        ".block-container {",
        "    padding-top: 0 !important;",
        "    padding-bottom: 0 !important;",
        "    padding-left: 0.9rem !important;",
        "    padding-right: 0.9rem !important;",
        "    max-width: 540px !important;",
        "    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;",
        "}",
        "@keyframes qrLogoFlow {",
        "    0% { opacity: 0; transform: translateY(16px) scale(0.9); }",
        "    45% { opacity: 1; transform: translateY(0px) scale(1.02); }",
        "    100% { opacity: 1; transform: translateY(-2px) scale(1); }",
        "}",
        "@keyframes qrTextFlow {",
        "    0% { opacity: 0; transform: translateY(10px); }",
        "    25% { opacity: 0; transform: translateY(10px); }",
        "    100% { opacity: 1; transform: translateY(0px); }",
        "}",
        ".qr-splash-screen {",
        "    min-height: 100dvh;",
        "    width: 100%;",
        "    display: flex;",
        "    flex-direction: column;",
        "    align-items: center;",
        "    justify-content: center;",
        "    text-align: center;",
        "    background: radial-gradient(circle at center, #FFFFFF 0%, #F4FAFF 78%, #E6F4FE 100%);",
        "    padding: 24px 18px;",
        "    box-sizing: border-box;",
        "    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;",
        "}",
        ".qr-logo-anim {",
        "    animation: qrLogoFlow 1.6s cubic-bezier(0.22, 1, 0.36, 1) forwards;",
        "    display: flex;",
        "    justify-content: center;",
        "    align-items: center;",
        "}",
        ".qr-brand-title {",
        "    margin-top: 18px;",
        "    font-size: 1.9rem;",
        "    font-weight: 800;",
        "    letter-spacing: -0.03em;",
        f"    color: {AZUL_ESCURO};",
        "    animation: qrTextFlow 1.8s ease forwards;",
        "}",
        f".qr-brand-title span {{ color: {OURO_ESTRADA}; }}",
        ".qr-brand-sub {",
        "    margin-top: 6px;",
        "    font-size: 0.96rem;",
        "    font-weight: 500;",
        "    color: #475569;",
        "    animation: qrTextFlow 2.0s ease forwards;",
        "}",
        "</style>",
        "<div class='qr-splash-screen'>",
        f"    <div class='qr-logo-anim'>{logo_html}</div>",
        "    <div class='qr-brand-title'>QUIKROLÊ <span>SP</span></div>",
        "    <div class='qr-brand-sub'>Bate-volta saindo de SP • Sem perrengue</div>",
        "</div>",
    ])
    st.markdown(splash_html, unsafe_allow_html=True)


# Captura query params de splash concluída ou geolocalização
qp = st.query_params
if qp.get("splash_done") == "1":
    st.session_state.abertura_vista = True

if "qlat" in qp and "qlon" in qp:
    try:
        st.session_state.user_lat = float(qp["qlat"])
        st.session_state.user_lon = float(qp["qlon"])
    except ValueError:
        pass

# ==============================================================================
# TELA DE ABERTURA EXCLUSIVA (AVANÇA VIA URL SEM TRAVAR A SESSÃO)
# ==============================================================================
if not st.session_state.abertura_vista:
    render_splash_exclusiva()
    delay_ms = int(DURACAO_ABERTURA * 1000)
    components.html(
        "<script>"
        "setTimeout(function() {"
        "  const url = new URL(window.parent.location.href);"
        "  url.searchParams.set('splash_done', '1');"
        "  window.parent.location.replace(url.toString());"
        f"}}, {delay_ms});"
        "</script>",
        height=0,
        width=0,
    )
    st.stop()
