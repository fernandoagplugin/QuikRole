import base64
from pathlib import Path
import time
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
DURACAO_ABERTURA = 5.0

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


# ==============================================================================
# TELA DE ABERTURA EXCLUSIVA (NADA ABAIXO É RENDERIZADO ENQUANTO ELA RODA)
# ==============================================================================
if not st.session_state.abertura_vista:
    render_splash_exclusiva()
    time.sleep(DURACAO_ABERTURA)
    st.session_state.abertura_vista = True
    st.rerun()

st.markdown(
    '<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">',
    unsafe_allow_html=True,
)

app_css = "\n".join([
    "<style>",
    "html, body, .stApp, .stMarkdown, p, h1, h2, h3, h4, h5, h6, li, span, div, button, input, label, select, textarea {",
    "    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;",
    "}",
    ".block-container {",
    "    padding-top: 1.1rem !important;",
    "    padding-bottom: 2.8rem !important;",
    "    padding-left: 0.9rem !important;",
    "    padding-right: 0.9rem !important;",
    "    max-width: 540px !important;",
    "}",
    "[data-testid='collapsedControl'] {display: none;}",
    "#MainMenu {visibility: hidden;}",
    "footer {visibility: hidden;}",
    "body, .stApp, .stMarkdown, p, h1, h2, h3, h4, li, span, div {",
    "    -webkit-user-select: none;",
    "    -moz-user-select: none;",
    "    -ms-user-select: none;",
    "    user-select: none;",
    "    -webkit-touch-callout: none;",
    "}",
    "/* Pills de vibe em Laranja/Ouro e Azul Escuro */",
    "div[data-testid='stPills'] button,",
    "button[data-testid='stBaseButton-pills'],",
    "button[data-testid='stBaseButton-pillsActive'] {",
    f"    background-color: rgba(245, 158, 11, 0.12) !important;",
    f"    color: {AZUL_ESCURO} !important;",
    f"    border-color: {OURO_ESTRADA} !important;",
    "    font-weight: 600 !important;",
    "}",
    "div[data-testid='stPills'] button[aria-pressed='true'],",
    "button[data-testid='stBaseButton-pillsActive'] {",
    f"    background-color: {AZUL_ESCURO} !important;",
    f"    color: {BRANCO} !important;",
    f"    border-color: {AZUL_ESCURO} !important;",
    "    font-weight: 700 !important;",
    "}",
    "/* Abas (st.tabs) com destaque em Azul Escuro e Laranja/Ouro */",
    "button[data-baseweb='tab'] {",
    f"    color: {CINZA_TEXTO} !important;",
    "    font-weight: 600 !important;",
    "}",
    "button[data-baseweb='tab'][aria-selected='true'] {",
    f"    color: {AZUL_ESCURO} !important;",
    "    font-weight: 700 !important;",
    "}",
    "div[data-testid='stTabs'] div[data-baseweb='tab-highlight'],",
    "div[data-testid='stTabs'] div[data-baseweb='tab-border'] {",
    f"    background-color: {OURO_ESTRADA} !important;",
    "}",
    "/* Sliders em Laranja/Ouro */",
    "div[data-testid='stSlider'] div[role='slider'] {",
    f"    background-color: {OURO_ESTRADA} !important;",
    f"    border-color: {AZUL_ESCURO} !important;",
    "}",
    "/* Badge de Vibe em Azul Escuro com borda Laranja/Ouro */",
    ".badge-vibe {",
    "    display: inline-block;",
    "    font-size: 0.75rem;",
    "    font-weight: 700;",
    "    padding: 3px 10px;",
    "    border-radius: 999px;",
    f"    background-color: {AZUL_ESCURO};",
    f"    color: {BRANCO};",
    f"    border: 1px solid {OURO_ESTRADA};",
    "    margin-bottom: 4px;",
    "}",
    ".brand-header {",
    "    display: flex;",
    "    align-items: center;",
    "    gap: 9px;",
    "    margin: 0;",
    "}",
    ".brand-header-title {",
    "    margin: 0;",
    "    font-size: 1.5rem;",
    "    font-weight: 800;",
    "    letter-spacing: -0.02em;",
    f"    color: {AZUL_ESCURO};",
    "    line-height: 1.15;",
    "}",
    f".brand-header-title span {{ color: {OURO_ESTRADA}; }}",
    "/* Botões secundários em Azul Escuro com acento Laranja/Ouro */",
    "div[data-testid='stVerticalBlock'] button[kind='secondary'] {",
    f"    background-color: {AZUL_ESCURO};",
    f"    color: {BRANCO};",
    f"    border: 1.5px solid {OURO_ESTRADA};",
    "    font-weight: 600;",
    "}",
    "div[data-testid='stVerticalBlock'] button[kind='secondary']:hover {",
    "    background-color: #002151;",
    f"    color: {BRANCO};",
    "}",
    "/* Botão primário em Laranja/Ouro com texto em Azul Escuro */",
    "div.stButton > button[kind='primary'] {",
    f"    background-color: {OURO_ESTRADA};",
    f"    color: {AZUL_ESCURO};",
    f"    border: 1.5px solid {AZUL_ESCURO};",
    "    font-weight: 700;",
    "}",
    "div.stButton > button[kind='primary']:hover {",
    "    background-color: #e08e06;",
    f"    color: {AZUL_ESCURO};",
    "}",
    ".kpi-row {",
    "    display: flex;",
    "    justify-content: space-between;",
    "    gap: 8px;",
    "    margin: 10px 0 10px 0;",
    "}",
    ".kpi-box {",
    "    flex: 1;",
    "    background-color: rgba(0, 47, 108, 0.05);",
    "    border: 1px solid rgba(0, 47, 108, 0.12);",
    "    border-radius: 10px;",
    "    padding: 8px 6px;",
    "    text-align: center;",
    "}",
    ".kpi-label {",
    "    font-size: 0.72rem;",
    "    font-weight: 500;",
    "    opacity: 0.75;",
    "    margin-bottom: 2px;",
    "}",
    ".kpi-value {",
    "    font-size: 1.02rem;",
    "    font-weight: 700;",
    f"    color: {AZUL_ESCURO};",
    "    letter-spacing: -0.01em;",
    "}",
    "[data-testid='stMetricLabel'] {",
    f"    color: {CINZA_TEXTO};",
    "    font-size: 0.8rem;",
    "    font-weight: 500;",
    "}",
    "[data-testid='stMetricValue'] {",
    f"    color: {AZUL_ESCURO};",
    "    font-weight: 700;",
    "}",
    ".winner-tag {",
    "    font-size: 0.9rem;",
    "    font-weight: 700;",
    f"    color: {OURO_ESTRADA};",
    "}",
    "[data-testid='stAlert'] {",
    "    background-color: rgba(245, 158, 11, 0.08);",
    f"    border-color: {OURO_ESTRADA};",
    f"    color: {CINZA_TEXTO};",
    "}",
    "</style>",
])
st.markdown(app_css, unsafe_allow_html=True)

components.html(
    "<script>"
    "const parentDoc = window.parent.document;"
    "if (!parentDoc.dataset.quikroleGuardsAttached) {"
    "  parentDoc.dataset.quikroleGuardsAttached = 'true';"
    "  parentDoc.addEventListener('contextmenu', event => event.preventDefault());"
    "  parentDoc.addEventListener('keydown', function(e) {"
    "    if ((e.ctrlKey || e.metaKey) && (e.key === 'c' || e.key === 'C' || e.key === 'u' || e.key === 'U')) {"
    "      e.preventDefault();"
    "    }"
    "  });"
    "}"
    "</script>",
    height=0,
    width=0,
)

DESTINOS = [
    {
        "nome": "Praia do Gonzaga",
        "regiao": "Litoral Sul • Santos",
        "vibe": "Praia & Mar",
        "distancia_km": 72,
        "tempo_horas": 1.3,
        "pedagio_ida_volta": 58.00,
        "estacionamento": 35.00,
        "alimentacao_pessoa": 75.00,
        "extra_pessoa": 25.00,
        "rodovia": "Imigrantes ou Anchieta",
        "lat": -23.9669,
        "lon": -46.3322,
        "maps_query": "Praia+do+Gonzaga+Santos+SP",
        "alerta": "Trânsito intenso na chegada a Santos nos fins de semana e feriados.",
        "dica_ouro": "Ótima estrutura urbana, jardins da orla e fácil acesso a cafés e restaurantes.",
        "plano_b": "Shoppings na orla, aquário ou museus da cidade.",
        "restaurantes": [
            "Restaurantes e cafés da Av. Ana Costa e orla do Gonzaga",
            "Opções de frutos do mar e pratos executivos na região",
        ],
        "mercados": [
            "Supermercados e padarias a poucos quarteirões da praia",
        ],
        "postos": [
            "Postos na Rod. Anchieta / Imigrantes e avenidas de acesso em Santos",
        ],
        "roteiro": [
            "07h30 • Saída de SP pela Imigrantes",
            "09h00 • Caminhada pela orla e praia no Gonzaga",
            "12h30 • Almoço na região",
            "15h00 • Passeio pelos jardins ou centro",
            "17h00 • Retorno para São Paulo",
        ],
    },
    {
        "nome": "Praia do Guaiúba",
        "regiao": "Litoral Sul • Guarujá",
        "vibe": "Praia & Mar",
        "distancia_km": 95,
        "tempo_horas": 1.6,
        "pedagio_ida_volta": 73.60,
        "estacionamento": 35.00,
        "alimentacao_pessoa": 75.00,
        "extra_pessoa": 25.00,
        "rodovia": "Imigrantes + Piaçaguera",
        "lat": -24.0161,
        "lon": -46.2917,
        "maps_query": "Praia+do+Guaiuba+Guaruja",
        "alerta": "Pedágio alto na Imigrantes, mas acesso rápido sem cruzar a ilha.",
        "dica_ouro": "Enseada fechada com poucas ondas; evite chegar após 9h30 em dias de sol.",
        "plano_b": "Aquário Acqua Mundo ou restaurantes cobertos na Enseada.",
        "restaurantes": [
            "Quiosques da orla do Guaiúba (porções e peixe frito)",
            "Restaurante Tahiti (próximo ao acesso da praia)",
            "Avelino's (clássico de frutos do mar na região)",
        ],
        "mercados": [
            "Mercadinho do Bairro no acesso ao Guaiúba",
            "Supermercado Pão de Açúcar / Extra no centro do Guarujá (10 min)",
        ],
        "postos": [
            "Posto Ipiranga na Av. Santos Dumont (antes do acesso ao bairro)",
            "Postos na Rod. Cônego Domênico Rangoni",
        ],
        "roteiro": [
            "07h00 • Saída de SP pela Imigrantes",
            "08h35 • Chegada no Guaiúba",
            "12h30 • Almoço nos quiosques da orla",
            "15h30 • Caminhada até o mirante",
            "16h30 • Retorno antes do fluxo da serra",
        ],
    },
    {
        "nome": "Praia de Pernambuco",
        "regiao": "Litoral Sul • Guarujá",
        "vibe": "Praia & Mar",
        "distancia_km": 102,
        "tempo_horas": 1.8,
        "pedagio_ida_volta": 73.60,
        "estacionamento": 40.00,
        "alimentacao_pessoa": 85.00,
        "extra_pessoa": 30.00,
        "rodovia": "Imigrantes + Piaçaguera + SP-061",
        "lat": -23.9708,
        "lon": -46.1978,
        "maps_query": "Praia+de+Pernambuco+Guaruja",
        "alerta": "Vagas na rua disputadas na alta temporada; estacionamentos pagos são práticos.",
        "dica_ouro": "Na maré baixa forma conexão com a Praia do Mar Casado ao lado.",
        "plano_b": "Restaurantes no entorno ou centrinho do Guarujá.",
        "restaurantes": [
            "Quiosques e restaurantes próximos à orla de Pernambuco",
            "Opções de peixes, petiscos e pratos à la carte",
        ],
        "mercados": [
            "Mercadinhos locais no acesso ao bairro",
        ],
        "postos": [
            "Postos na Rod. Cônego Domênico Rangoni e acesso ao Guarujá",
        ],
        "roteiro": [
            "07h00 • Saída de SP",
            "08h50 • Chegada em Pernambuco",
            "12h30 • Almoço na região",
            "15h00 • Descanso à beira-mar",
            "16h30 • Retorno antes do pico",
        ],
    },
    {
        "nome": "Riviera de São Lourenço",
        "regiao": "Litoral • Bertioga",
        "vibe": "Praia & Mar",
        "distancia_km": 115,
        "tempo_horas": 1.9,
        "pedagio_ida_volta": 56.00,
        "estacionamento": 45.00,
        "alimentacao_pessoa": 105.00,
        "extra_pessoa": 35.00,
        "rodovia": "Ayrton Senna + Mogi-Bertioga (SP-098)",
        "lat": -23.7864,
        "lon": -46.0042,
        "maps_query": "Riviera+de+Sao+Lourenco+Bertioga",
        "alerta": "Atenção à neblina e curvas na serra da Mogi-Bertioga.",
        "dica_ouro": "Faixa de areia ampla, organizada e fácil de parar perto dos módulos.",
        "plano_b": "Shopping da Riviera e restaurantes cobertos no complexo.",
        "restaurantes": [
            "Restaurantes dos módulos e do shopping da Riviera",
            "Quiosques organizados na praia",
        ],
        "mercados": [
            "Supermercados e empórios dentro da Riviera",
        ],
        "postos": [
            "Postos na Rod. Mogi-Bertioga e arredores de Bertioga",
        ],
        "roteiro": [
            "07h00 • Saída de SP pela Ayrton Senna / Mogi-Bertioga",
            "09h00 • Praia na Riviera",
            "13h00 • Almoço na região",
            "15h30 • Caminhada na orla",
            "16h45 • Retorno para São Paulo",
        ],
    },
    {
        "nome": "Praia de Paúba",
        "regiao": "Litoral Norte • São Sebastião",
        "vibe": "Praia & Mar",
        "distancia_km": 175,
        "tempo_horas": 2.6,
        "pedagio_ida_volta": 34.40,
        "estacionamento": 40.00,
        "alimentacao_pessoa": 85.00,
        "extra_pessoa": 30.00,
        "rodovia": "Ayrton Senna + Tamoios + Rio-Santos",
        "lat": -23.7964,
        "lon": -45.5542,
        "maps_query": "Praia+de+Pauba+Sao+Sebastiao",
        "alerta": "Trecho de serra e pista simples na Rio-Santos; saia antes das 6h30.",
        "dica_ouro": "Vagas na rua acabam cedo; estacione perto do canto esquerdo e caminhe até Maresias pela trilha rápida.",
        "plano_b": "Almoço caiçara coberto no centrinho de Maresias (5 min).",
        "restaurantes": [
            "Restaurante Terral (PF caiçara e peixe fresco)",
            "Bar do Meio / quiosques locais na areia",
            "Badauê Maresias (5 min de carro, opção mais sofisticada)",
        ],
        "mercados": [
            "Mercadinho Paúba (básico para água, gelo e snacks na entrada)",
            "Supermercado Krill em Maresias (3 km, estrutura completa)",
        ],
        "postos": [
            "Postos na Rod. Tamoios (antes da descida da serra)",
            "Posto BR na entrada de Maresias (3 km antes de Paúba)",
        ],
        "roteiro": [
            "06h15 • Saída de SP (Tamoios livre)",
            "08h50 • Chegada em Paúba + café local",
            "09h30 • Praia tranquila e mar calmo",
            "13h00 • Almoço PF caiçara pé na areia",
            "16h00 • Retorno antes do pico da serra",
        ],
    },
    {
        "nome": "Praia de Maresias",
        "regiao": "Litoral Norte • São Sebastião",
        "vibe": "Praia & Mar",
        "distancia_km": 178,
        "tempo_horas": 2.7,
        "pedagio_ida_volta": 34.40,
        "estacionamento": 45.00,
        "alimentacao_pessoa": 95.00,
        "extra_pessoa": 35.00,
        "rodovia": "Ayrton Senna + Tamoios + Rio-Santos",
        "lat": -23.7917,
        "lon": -45.5653,
        "maps_query": "Praia+de+Maresias+Sao+Sebastiao",
        "alerta": "Trânsito mais movimentado na orla e entrada do bairro em dias de sol.",
        "dica_ouro": "Ótima infraestrutura de praia, quiosques e restaurantes ao alcance de poucos passos.",
        "plano_b": "Restaurantes e cafés na entrada de Maresias ou na Rio-Santos.",
        "restaurantes": [
            "Quiosques e restaurantes da orla de Maresias",
            "Opções variadas de frutos do mar, lanches e pratos à la carte",
        ],
        "mercados": [
            "Supermercado Krill e mercados de apoio na região",
        ],
        "postos": [
            "Posto BR na entrada de Maresias e postos na Rod. Tamoios",
        ],
        "roteiro": [
            "06h15 • Saída de SP",
            "09h00 • Chegada em Maresias",
            "13h00 • Almoço na praia ou centrinho",
            "15h30 • Pausa para café",
            "16h15 • Retorno antes do congestionamento",
        ],
    },
    {
        "nome": "Praia de Boiçucanga",
        "regiao": "Litoral Norte • São Sebastião",
        "vibe": "Praia & Mar",
        "distancia_km": 182,
        "tempo_horas": 2.8,
        "pedagio_ida_volta": 34.40,
        "estacionamento": 35.00,
        "alimentacao_pessoa": 85.00,
        "extra_pessoa": 30.00,
        "rodovia": "Ayrton Senna + Tamoios + Rio-Santos",
        "lat": -23.7819,
        "lon": -45.6225,
        "maps_query": "Praia+de+Boicucanga+Sao+Sebastiao",
        "alerta": "Atenção à movimentação de veículos na Rio-Santos na altura do bairro.",
        "dica_ouro": "Bom comércio local e acesso rápido tanto para areia quanto para trilhas próximas.",
        "plano_b": "Comércio e restaurantes na região de Boiçucanga.",
        "restaurantes": [
            "Restaurantes e quiosques em Boiçucanga",
            "Lanchonetes e pizzarias no entorno",
        ],
        "mercados": [
            "Mercados e padarias em Boiçucanga",
        ],
        "postos": [
            "Postos na região de Boiçucanga e Rod. Tamoios",
        ],
        "roteiro": [
            "06h15 • Saída de SP",
            "09h05 • Chegada em Boiçucanga",
            "13h00 • Almoço local",
            "15h30 • Caminhada na praia",
            "16h15 • Retorno para SP",
        ],
    },
    {
        "nome": "Praia de Camburi",
        "regiao": "Litoral Norte • São Sebastião",
        "vibe": "Praia & Mar",
        "distancia_km": 188,
        "tempo_horas": 2.9,
        "pedagio_ida_volta": 34.40,
        "estacionamento": 35.00,
        "alimentacao_pessoa": 90.00,
        "extra_pessoa": 35.00,
        "rodovia": "Ayrton Senna + Tamoios + Rio-Santos",
        "lat": -23.7636,
        "lon": -45.6358,
        "maps_query": "Praia+de+Camburi+Sao+Sebastiao",
        "alerta": "Trechos de pista simples na Rio-Santos; saia cedo.",
        "dica_ouro": "Visual bonito entre mata e mar, com boa vibe para passar o dia.",
        "plano_b": "Cafés e restaurantes na região de Camburi / Boiçucanga.",
        "restaurantes": [
            "Restaurantes e quiosques em Camburi",
            "Opções gastronômicas na rodovia e orla",
        ],
        "mercados": [
            "Mercadinhos locais no acesso a Camburi",
        ],
        "postos": [
            "Postos nas proximidades de Boiçucanga e Tamoios",
        ],
        "roteiro": [
            "06h00 • Saída de SP",
            "09h00 • Chegada em Camburi",
            "13h00 • Almoço na região",
            "15h30 • Descanso na praia",
            "16h00 • Retorno antes do pico",
        ],
    },
    {
        "nome": "Praia de Juquehy",
        "regiao": "Litoral Norte • São Sebastião",
        "vibe": "Praia & Mar",
        "distancia_km": 170,
        "tempo_horas": 2.6,
        "pedagio_ida_volta": 34.40,
        "estacionamento": 35.00,
        "alimentacao_pessoa": 90.00,
        "extra_pessoa": 30.00,
        "rodovia": "Ayrton Senna + Tamoios + Rio-Santos",
        "lat": -23.7678,
        "lon": -45.7442,
        "maps_query": "Praia+de+Juquehy+Sao+Sebastiao",
        "alerta": "Curvas e pista simples na Rio-Santos; mantenha atenção na volta.",
        "dica_ouro": "Praia extensa com boa estrutura e fácil acesso a serviços no entorno.",
        "plano_b": "Comércio e restaurantes locais em Juquehy.",
        "restaurantes": [
            "Restaurantes e quiosques em Juquehy",
            "Opções de pratos caseiros, peixes e lanches",
        ],
        "mercados": [
            "Mercados e conveniências em Juquehy",
        ],
        "postos": [
            "Postos ao longo do trajeto até a costa sul de São Sebastião",
        ],
        "roteiro": [
            "06h15 • Saída de SP",
            "08h50 • Chegada em Juquehy",
            "13h00 • Almoço na região",
            "15h30 • Caminhada à beira-mar",
            "16h15 • Retorno para SP",
        ],
    },
    {
        "nome": "Santo Antônio do Pinhal",
        "regiao": "Serra da Mantiqueira",
        "vibe": "Serra & Frio",
        "distancia_km": 170,
        "tempo_horas": 2.5,
        "pedagio_ida_volta": 38.00,
        "estacionamento": 20.00,
        "alimentacao_pessoa": 110.00,
        "extra_pessoa": 35.00,
        "rodovia": "Ayrton Senna + Carvalho Pinto + SP-046",
        "lat": -22.8256,
        "lon": -45.6625,
        "maps_query": "Santo+Antonio+do+Pinhal+SP",
        "alerta": "Subida de serra sinuosa no trecho final; atenção à neblina à tarde.",
        "dica_ouro": "Mais vazia e barata que Campos do Jordão a poucos km de distância.",
        "plano_b": "Roteiro de trutas, fondues e cervejarias cobertas.",
        "restaurantes": [
            "Restaurante Arco-Íris (especializado em trutas com vista)",
            "Donna Pinha (gastronomia da serra no centrinho)",
            "Bistrô Seu Benedito (aconchegante e bem avaliado)",
        ],
        "mercados": [
            "Supermercado Pinhalense (no centro, bom para vinhos e queijos)",
            "Empórios locais na Av. Ministro Nelson Hungria",
        ],
        "postos": [
            "Posto Shell no trevo de acesso ao centro de Santo Antônio",
            "Postos na Carvalho Pinto antes de pegar a SP-046",
        ],
        "roteiro": [
            "07h30 • Saída de SP pela Ayrton Senna",
            "10h00 • Vista panorâmica no Pico Agudo",
            "12h30 • Almoço de truta na cidade",
            "14h30 • Jardim dos Pinhais Ecco Parque",
            "17h00 • Café colonial e retorno",
        ],
    },
    {
        "nome": "São Roque (Roteiro do Vinho)",
        "regiao": "Interior • 68 km de SP",
        "vibe": "Gastronomia",
        "distancia_km": 68,
        "tempo_horas": 1.2,
        "pedagio_ida_volta": 24.80,
        "estacionamento": 15.00,
        "alimentacao_pessoa": 120.00,
        "extra_pessoa": 40.00,
        "rodovia": "Castello Branco ou Raposo Tavares",
        "lat": -23.5683,
        "lon": -47.1206,
        "maps_query": "Estrada+do+Vinho+Sao+Roque",
        "alerta": "Trânsito lento na Estrada do Vinho entre 12h e 15h.",
        "dica_ouro": "Deguste nas vinícolas menores de manhã e almoce após as 14h.",
        "plano_b": "100% aproveitável com chuva (vinícolas e restaurantes).",
        "restaurantes": [
            "Quinta do Olivardo (culinária portuguesa e bolinho de bacalhau)",
            "Vila Don Patto (complexo com restaurante português e italiano)",
            "Cantina Tia Lina (massas artesanais e alcachofra)",
        ],
        "mercados": [
            "Lojas de fábrica e empórios ao longo da Estrada do Vinho",
            "Supermercado São Roque (no centro, 5 min da entrada do roteiro)",
        ],
        "postos": [
            "Posto Graal na Rod. Castello Branco (km 56)",
            "Posto Ipiranga na Av. Bandeirantes (acesso à Estrada do Vinho)",
        ],
        "roteiro": [
            "08h30 • Saída de SP pela Castello",
            "09h45 • Degustação na primeira vinícola",
            "12h00 • Passeio na Fazenda Angolana",
            "14h00 • Almoço na Estrada do Vinho",
            "16h30 • Compras e volta para SP",
        ],
    },
    {
        "nome": "Holambra",
        "regiao": "Interior • 130 km de SP",
        "vibe": "Gastronomia",
        "distancia_km": 130,
        "tempo_horas": 2.0,
        "pedagio_ida_volta": 42.00,
        "estacionamento": 15.00,
        "alimentacao_pessoa": 95.00,
        "extra_pessoa": 30.00,
        "rodovia": "Bandeirantes + SP-340",
        "lat": -22.6322,
        "lon": -47.0564,
        "maps_query": "Holambra+SP",
        "alerta": "Movimento alto nos fins de semana em campos de flores e restaurantes.",
        "dica_ouro": "Chegue de manhã para fotos e almoce fora do horário de pico.",
        "plano_b": "Confeitarias holandesas, restaurantes e lojas cobertas no centro.",
        "restaurantes": [
            "Restaurante Casa Bela (culinária holandesa e pratos variados)",
            "Zoet en Zout (café e gastronomia típica)",
            "Restaurantes na Rua Dória Vasconcelos",
        ],
        "mercados": [
            "Empórios e lojas de flores/plantas na cidade",
            "Mercados no centro de Holambra",
        ],
        "postos": [
            "Postos na Rod. dos Bandeirantes",
            "Postos no acesso pela SP-340 / SP-107",
        ],
        "roteiro": [
            "07h30 • Saída de SP pela Bandeirantes",
            "09h30 • Chegada e visita aos campos de flores",
            "12h30 • Almoço típico em Holambra",
            "14h30 • Passeio no Deck do Amor e compras",
            "16h30 • Retorno para São Paulo",
        ],
    },
    {
        "nome": "Paranapiacaba",
        "regiao": "ABC • Serra do Mar",
        "vibe": "Trilha & Cultura",
        "distancia_km": 60,
        "tempo_horas": 1.2,
        "pedagio_ida_volta": 0.00,
        "estacionamento": 25.00,
        "alimentacao_pessoa": 65.00,
        "extra_pessoa": 40.00,
        "rodovia": "Anchieta + Índio Tibiriçá",
        "lat": -23.7775,
        "lon": -46.3008,
        "maps_query": "Paranapiacaba+Santo+Andre",
        "alerta": "Neblina densa após 14h; leve corta-vento mesmo no verão.",
        "dica_ouro": "Zero pedágio! Trilhas na mata exigem monitor local na entrada.",
        "plano_b": "Museu Castelo, Clube Lyra-Serrano e cafés históricos.",
        "restaurantes": [
            "Bar da Zilda (comida caseira tradicional na parte baixa)",
            "Estação Cavina (ambiente histórico e pratos típicos)",
            "Cafés com doces de cambuci na rua principal",
        ],
        "mercados": [
            "Mercearias pequenas na vila (leve dinheiro/Pix, sinal oscila)",
            "Mercados maiores apenas em Rio Grande da Serra (15 min antes)",
        ],
        "postos": [
            "Não há posto dentro da vila — abasteça na Rod. Índio Tibiriçá ou em Rio Grande da Serra"
        ],
        "roteiro": [
            "08h00 • Saída de SP",
            "09h15 • Café da manhã na vila inglesa",
            "10h00 • Trilha guiada ou tour ferroviário",
            "13h00 • Almoço caseiro na vila",
            "15h30 • Fotos na passarela e retorno",
        ],
    },
    {
        "nome": "Embu das Artes",
        "regiao": "Região Metropolitana • Oeste",
        "vibe": "Trilha & Cultura",
        "distancia_km": 32,
        "tempo_horas": 0.8,
        "pedagio_ida_volta": 0.00,
        "estacionamento": 20.00,
        "alimentacao_pessoa": 75.00,
        "extra_pessoa": 25.00,
        "rodovia": "Régis Bittencourt (BR-116)",
        "lat": -23.6489,
        "lon": -46.8522,
        "maps_query": "Embu+das+Artes+SP",
        "alerta": "Trânsito intenso na Régis Bittencourt nos fins de semana.",
        "dica_ouro": "Ideal para meio período ou bate-volta curto sem pedágio.",
        "plano_b": "Feira de artes, galerias e restaurantes no centro histórico.",
        "restaurantes": [
            "Restaurantes no Largo dos Jesuítas e ruas ao redor",
            "Cafés e docerias no centro",
        ],
        "mercados": [
            "Mercados e conveniências ao longo da via de acesso",
        ],
        "postos": [
            "Postos na Rod. Régis Bittencourt",
        ],
        "roteiro": [
            "09h00 • Saída de SP",
            "09h50 • Chegada ao centro histórico",
            "10h30 • Passeio pelas feiras, ateliês e museus",
            "12h30 • Almoço na cidade",
            "15h30 • Retorno para São Paulo",
        ],
    },
]


def voltar_inicio():
    st.session_state.destino_ativo = None
    st.session_state.mostrar_escolha_rota = False


def calcular_custos(d, pessoas):
    km_total = d["distancia_km"] * 2
    combustivel = km_total * CUSTO_KM_FLEX
    fixo_carro = combustivel + d["pedagio_ida_volta"] + d["estacionamento"]
    variavel_total = (d["alimentacao_pessoa"] + d["extra_pessoa"]) * pessoas
    total_geral = fixo_carro + variavel_total
    por_pessoa = total_geral / pessoas
    return {
        "km_total": km_total,
        "combustivel": combustivel,
        "total_geral": total_geral,
        "por_pessoa": por_pessoa,
    }


def render_kpi_row(tempo_txt, pessoa_txt, grupo_txt):
    kpi_html = (
        "<div class='kpi-row'>"
        "<div class='kpi-box'><div class='kpi-label'>⏱️ Estrada</div>"
        f"<div class='kpi-value'>{tempo_txt}</div></div>"
        "<div class='kpi-box'><div class='kpi-label'>💸 Por pessoa</div>"
        f"<div class='kpi-value'>{pessoa_txt}</div></div>"
        "<div class='kpi-box'><div class='kpi-label'>👥 Grupo</div>"
        f"<div class='kpi-value'>{grupo_txt}</div></div>"
        "</div>"
    )
    st.markdown(kpi_html, unsafe_allow_html=True)


def obter_urls_rota(destino):
    tem_gps = (
        st.session_state.user_lat is not None
        and st.session_state.user_lon is not None
    )

    dest_coords = f"{destino['lat']},{destino['lon']}"

    if tem_gps:
        orig_lat = st.session_state.user_lat
        orig_lon = st.session_state.user_lon
        origem_desc = "Sua localização atual (GPS)"
        gmaps_url = (
            "https://www.google.com/maps/dir/?api=1"
            f"&origin={orig_lat},{orig_lon}"
            f"&destination={dest_coords}"
            "&travelmode=driving"
        )
        waze_url = (
            f"https://waze.com/ul?ll={destino['lat']},{destino['lon']}"
            f"&from={orig_lat},{orig_lon}&navigate=yes"
        )
    else:
        origem_desc = "Seu local atual (via Google Maps / Waze)"
        gmaps_url = (
            "https://www.google.com/maps/dir/?api=1"
            f"&destination={dest_coords}"
            "&travelmode=driving"
        )
        waze_url = (
            f"https://waze.com/ul?ll={destino['lat']},{destino['lon']}&navigate=yes"
        )

    return gmaps_url, waze_url, origem_desc


def render_mapa_rota_interativo(destino):
    tem_gps = (
        st.session_state.user_lat is not None
        and st.session_state.user_lon is not None
    )
    orig_lat = st.session_state.user_lat if tem_gps else ORIGEM_SP_LAT
    orig_lon = st.session_state.user_lon if tem_gps else ORIGEM_SP_LON
    orig_nome = ("Você (GPS)" if tem_gps else "São Paulo (SP)").replace('"', "")
    dest_nome = destino["nome"].replace('"', "")
    dest_lat = destino["lat"]
    dest_lon = destino["lon"]

    html_map = "\n".join([
        "<!DOCTYPE html>",
        "<html>",
        "<head>",
        "<meta name='viewport' content='width=device-width, initial-scale=1.0'>",
        "<link rel='stylesheet' href='https://unpkg.com/leaflet@1.9.4/dist/leaflet.css'/>",
        "<script src='https://unpkg.com/leaflet@1.9.4/dist/leaflet.js'></script>",
        "<style>",
        "html, body, #map { height: 100%; width: 100%; margin: 0; padding: 0; border-radius: 12px; font-family: 'Plus Jakarta Sans', sans-serif; }",
        ".gps-btn { position: absolute; top: 10px; right: 10px; z-index: 999; background: #FFFFFF; color: #002F6C; border: 1.5px solid #F59E0B; border-radius: 8px; padding: 6px 10px; font-size: 12px; font-weight: 700; cursor: pointer; box-shadow: 0 2px 6px rgba(0,0,0,0.12); }",
        "</style>",
        "</head>",
        "<body>",
        "<button class='gps-btn' onclick='usarMeuLocal()'>📍 Meu local</button>",
        "<div id='map'></div>",
        "<script>",
        f"const origLat = {orig_lat};",
        f"const origLon = {orig_lon};",
        f"const destLat = {dest_lat};",
        f"const destLon = {dest_lon};",
        f'const origNome = "{orig_nome}";',
        f'const destNome = "{dest_nome}";',
        "const map = L.map('map');",
        "L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 18, attribution: '&copy; OpenStreetMap' }).addTo(map);",
        "L.circleMarker([origLat, origLon], { radius: 7, color: '#002F6C', fillColor: '#1BBDF3', fillOpacity: 1, weight: 2.5 }).addTo(map).bindPopup('<b>Origem:</b> ' + origNome);",
        "L.circleMarker([destLat, destLon], { radius: 8, color: '#002F6C', fillColor: '#F59E0B', fillOpacity: 1, weight: 2.5 }).addTo(map).bindPopup('<b>Destino:</b> ' + destNome);",
        "const linha = L.polyline([[origLat, origLon], [destLat, destLon]], { color: '#002F6C', weight: 3.5, dashArray: '8, 8' }).addTo(map);",
        "map.fitBounds(linha.getBounds(), { padding: [28, 28] });",
        "function usarMeuLocal() {",
        "  if (!navigator.geolocation) { alert('Seu navegador não suporta geolocalização.'); return; }",
        "  navigator.geolocation.getCurrentPosition(",
        "    (pos) => {",
        "      const lat = pos.coords.latitude.toFixed(6);",
        "      const lon = pos.coords.longitude.toFixed(6);",
        "      const url = new URL(window.parent.location.href);",
        "      url.searchParams.set('qlat', lat);",
        "      url.searchParams.set('qlon', lon);",
        "      window.parent.location.href = url.toString();",
        "    },",
        "    () => { alert('Não foi possível acessar sua localização. Mantendo São Paulo (SP) como referência.'); }",
        "  );",
        "}",
        "</script>",
        "</body>",
        "</html>",
    ])
    components.html(html_map, height=260)


qp = st.query_params
if "qlat" in qp and "qlon" in qp:
    try:
        st.session_state.user_lat = float(qp["qlat"])
        st.session_state.user_lon = float(qp["qlon"])
    except ValueError:
        pass


# ==============================================================================
# VISÃO 2: PÁGINA COMPLETA DO ROLÊ SELECIONADO
# ==============================================================================
if st.session_state.destino_ativo is not None:
    destino = next(
        (d for d in DESTINOS if d["nome"] == st.session_state.destino_ativo),
        None,
    )
    if destino:
        nav_col1, nav_col2 = st.columns([1.2, 1.8])
        nav_col1.button(
            "← Voltar",
            key="btn_top_voltar",
            on_click=voltar_inicio,
            use_container_width=True,
        )
        nav_col2.button(
            "Início • QUIKROLÊ SP",
            key="btn_top_home",
            on_click=voltar_inicio,
            use_container_width=True,
        )

        st.divider()

        custos = calcular_custos(destino, st.session_state.pessoas)
        gmaps_url, waze_url, origem_desc = obter_urls_rota(destino)

        st.markdown(
            f"<span class='badge-vibe'>{destino['vibe']}</span>"
            f"<h2 style='margin:0; color:{AZUL_ESCURO};'>{destino['nome']}</h2>"
            f"<p style='margin:0 0 12px 0; font-size:0.95rem; opacity:0.9;'>📍 {destino['regiao']} • Via {destino['rodovia']}</p>",
            unsafe_allow_html=True,
        )

        render_kpi_row(
            f"{destino['tempo_horas']:.1f}h ({destino['distancia_km']}km)",
            f"R$ {custos['por_pessoa']:.0f}",
            f"{st.session_state.pessoas}x • R$ {custos['total_geral']:.0f}",
        )

        st.markdown(f"### 🗺️ Rota até {destino['nome']}")
        st.caption(
            f"Partida na navegação: **{origem_desc}** • Referência no mapa: São Paulo (SP)."
        )
        render_mapa_rota_interativo(destino)

        if st.button(
            "Iniciar rota",
            key="btn_iniciar_rota",
            type="primary",
            use_container_width=True,
        ):
            st.session_state.mostrar_escolha_rota = (
                not st.session_state.mostrar_escolha_rota
            )

        if st.session_state.mostrar_escolha_rota:
            st.caption("Escolha o aplicativo (ele usará sua localização atual):")
            col_m1, col_m2 = st.columns(2)
            col_m1.link_button(
                "Google Maps",
                gmaps_url,
                use_container_width=True,
            )
            col_m2.link_button(
                "Waze",
                waze_url,
                use_container_width=True,
            )

        p_tab1, p_tab2, p_tab3 = st.tabs(
            ["🏪 Onde Ir & Apoio", "⏱️ Roteiro", "💰 Custos"]
        )

        with p_tab1:
            st.markdown(f"#### 🍽️ Restaurantes & Onde Comer em {destino['nome']}")
            for r in destino["restaurantes"]:
                st.write(f"• {r}")

            st.markdown("#### 🛒 Mercados & Conveniência")
            for m in destino["mercados"]:
                st.write(f"• {m}")

            st.markdown("#### ⛽ Postos de Combustível")
            for p in destino["postos"]:
                st.write(f"• {p}")

        with p_tab2:
            st.markdown(f"#### 🕒 Cronograma Anti-Perrengue em {destino['nome']}")
            for passo in destino["roteiro"]:
                st.write(f"• {passo}")
            st.info(f"💡 **Dica de ouro:** {destino['dica_ouro']}")
            st.warning(f"⚠️ **Atenção na estrada:** {destino['alerta']}")
            st.success(f"🌧️ **Plano B (se chover):** {destino['plano_b']}")

        with p_tab3:
            st.markdown(
                f"#### 💸 Estimativa para {st.session_state.pessoas} pessoa(s)"
            )
            st.write(
                f"• ⛽ Combustível aprox. ({custos['km_total']} km • média Flex): **R$ {custos['combustivel']:.2f}**\n"
                f"• 🛣️ Pedágios (ida e volta): **R$ {destino['pedagio_ida_volta']:.2f}**\n"
                f"• 🅿️ Estacionamento: **R$ {destino['estacionamento']:.2f}**\n"
                f"• 🍽️ Alimentação + Extras ({st.session_state.pessoas}x): **R$ {(destino['alimentacao_pessoa'] + destino['extra_pessoa']) * st.session_state.pessoas:.2f}**"
            )
            st.divider()
            st.metric(
                "Total Estimado por Pessoa",
                f"R$ {custos['por_pessoa']:.2f}",
                f"Total do grupo: R$ {custos['total_geral']:.2f}",
            )

        st.divider()
        st.button(
            "← Voltar para a Página Inicial",
            key="btn_bottom_voltar",
            on_click=voltar_inicio,
            type="primary",
            use_container_width=True,
        )

        st.stop()


# ==============================================================================
# VISÃO 1: TELA INICIAL (LISTA DE ROLÊS E BATALHA)
# ==============================================================================
st.markdown(
    f"<div class='brand-header'>"
    f"{obter_mini_logo_html(30)}"
    f"<h2 class='brand-header-title'>QUIKROLÊ <span>SP</span></h2>"
    f"</div>",
    unsafe_allow_html=True,
)
st.caption("Bate-volta saindo de São Paulo (capital): distância, tempo de estrada e custo por pessoa.")

resumo_filtro = (
    f"🎛️ Ajustar Rolê • {st.session_state.pessoas} pess. • até {st.session_state.distancia_max} km • "
    f"até {st.session_state.tempo_max:.1f}h • R$ {st.session_state.orcamento_max}/pess"
)

if st.button(resumo_filtro, key="btn_toggle_filtro", use_container_width=True):
    st.session_state.filtro_aberto = not st.session_state.filtro_aberto
    st.rerun()

if st.session_state.filtro_aberto:
    with st.container(border=True):
        c1, c2 = st.columns(2)
        c1.number_input("Quantas pessoas?", 1, 6, key="pessoas")
        c2.slider("Distância máx. de ida (km)", 30, 350, step=10, key="distancia_max")

        c3, c4 = st.columns(2)
        c3.slider("Estrada máx. (h)", 0.5, 4.5, step=0.5, key="tempo_max")
        c4.slider("Orçamento máx./pess (R$)", 100, 800, step=25, key="orcamento_max")

        st.caption(
            "⛽ Saídas de SP capital • Custos fixos do carro (combustível Flex, pedágio e estacionamento) divididos pelo grupo."
        )

        if st.button("Concluir ajustes", key="btn_fechar_filtro", use_container_width=True):
            st.session_state.filtro_aberto = False
            st.rerun()

todas_vibes = sorted(list(set(d["vibe"] for d in DESTINOS)))
vibe_selecionada = st.pills(
    "Qual a vibe de hoje?",
    options=todas_vibes,
    selection_mode="multi",
    default=todas_vibes,
)

vibes_ativas = vibe_selecionada if vibe_selecionada else todas_vibes
resultados = []
for d in DESTINOS:
    c = calcular_custos(d, st.session_state.pessoas)
    if (
        d["vibe"] in vibes_ativas
        and d["distancia_km"] <= st.session_state.distancia_max
        and d["tempo_horas"] <= st.session_state.tempo_max
        and c["por_pessoa"] <= st.session_state.orcamento_max
    ):
        entrada = dict(d)
        entrada.update(c)
        resultados.append(entrada)

tab1, tab2 = st.tabs(["🧭 Explorar Rolês", "⚔️ Batalha 1x1"])

with tab1:
    if not resultados:
        st.warning(
            "Nenhum rolê coube nesses filtros. Abra **Ajustar Rolê** para ampliar distância (km), tempo ou orçamento."
        )
    else:
        st.caption(
            f"Mostrando **{len(resultados)}** opções saindo de SP até **{st.session_state.distancia_max} km** e **R$ {st.session_state.orcamento_max}/pessoa**:"
        )

        for item in resultados:
            with st.container(border=True):
                st.markdown(
                    f"<span class='badge-vibe'>{item['vibe']}</span>"
                    f"<h4 style='margin:0;'>{item['nome']}</h4>"
                    f"<p style='margin:0; font-size:0.82rem; opacity:0.75;'>📍 {item['regiao']} • {item['distancia_km']} km</p>",
                    unsafe_allow_html=True,
                )

                render_kpi_row(
                    f"{item['tempo_horas']:.1f}h ({item['distancia_km']}km)",
                    f"R$ {item['por_pessoa']:.0f}",
                    f"{st.session_state.pessoas}x • R$ {item['total_geral']:.0f}",
                )

                if st.button(
                    f"Abrir página de {item['nome']} →",
                    key=f"btn_{item['nome']}",
                    use_container_width=True,
                ):
                    st.session_state.filtro_aberto = False
                    st.session_state.destino_ativo = item["nome"]
                    st.session_state.mostrar_escolha_rota = False
                    st.rerun()

with tab2:
    nomes = [d["nome"] for d in DESTINOS]
    col_a, col_b = st.columns(2)
    esc1 = col_a.selectbox("Opção A", nomes, index=0)
    esc2 = col_b.selectbox("Opção B", nomes, index=4)

    d1 = next(d for d in DESTINOS if d["nome"] == esc1)
    d2 = next(d for d in DESTINOS if d["nome"] == esc2)
    c1 = calcular_custos(d1, st.session_state.pessoas)
    c2 = calcular_custos(d2, st.session_state.pessoas)

    mais_barato = d1["nome"] if c1["por_pessoa"] < c2["por_pessoa"] else d2["nome"]
    mais_rapido = d1["nome"] if d1["tempo_horas"] < d2["tempo_horas"] else d2["nome"]
    st.info(
        f"🏆 **Mais econômico:** {mais_barato}  \n"
        f"⚡ **Mais perto:** {mais_rapido}"
    )

    for titulo, val1, val2, melhor in [
        (
            "💸 Custo por pessoa",
            f"R$ {c1['por_pessoa']:.0f}",
            f"R$ {c2['por_pessoa']:.0f}",
            1 if c1["por_pessoa"] < c2["por_pessoa"] else 2,
        ),
        (
            "⏱️ Tempo de estrada",
            f"{d1['tempo_horas']:.1f}h ({d1['distancia_km']} km)",
            f"{d2['tempo_horas']:.1f}h ({d2['distancia_km']} km)",
            1 if d1["tempo_horas"] < d2["tempo_horas"] else 2,
        ),
        (
            "⛽ Combustível aprox. (Flex) + Pedágio",
            f"R$ {c1['combustivel'] + d1['pedagio_ida_volta']:.0f}",
            f"R$ {c2['combustivel'] + d2['pedagio_ida_volta']:.0f}",
            1
            if (c1["combustivel"] + d1["pedagio_ida_volta"])
            < (c2["combustivel"] + d2["pedagio_ida_volta"])
            else 2,
        ),
    ]:
        with st.container(border=True):
            st.caption(titulo)
            ca, cb = st.columns(2)
            ca.markdown(
                f"**{d1['nome']}**  \n{val1} <span class='winner-tag'>{'✅' if melhor == 1 else ''}</span>",
                unsafe_allow_html=True,
            )
            cb.markdown(
                f"**{d2['nome']}**  \n{val2} <span class='winner-tag'>{'✅' if melhor == 2 else ''}</span>",
                unsafe_allow_html=True,
            )

    b_col1, b_col2 = st.columns(2)
    if b_col1.button(f"Ver {d1['nome']} →", key="bat_btn_1", use_container_width=True):
        st.session_state.filtro_aberto = False
        st.session_state.destino_ativo = d1["nome"]
        st.session_state.mostrar_escolha_rota = False
        st.rerun()
    if b_col2.button(f"Ver {d2['nome']} →", key="bat_btn_2", use_container_width=True):
        st.session_state.filtro_aberto = False
        st.session_state.destino_ativo = d2["nome"]
        st.session_state.mostrar_escolha_rota = False
        st.rerun()
