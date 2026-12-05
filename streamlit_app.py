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
BRANCO = "#FFFFFF"
CINZA_TEXTO = "rgba(0, 0, 0, 0.75)"

# Parâmetro padrão realista: média de carro Flex na estrada (R$/km)
CUSTO_KM_FLEX = 0.52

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

    /* Pílulas de seleção (st.pills) em Azul Escuro */
    div[data-testid="stPills"] button {{
        border-color: {AZUL_ESCURO} !important;
        color: {AZUL_ESCURO} !important;
        background-color: {BRANCO} !important;
        border-radius: 999px !important;
        font-weight: 600 !important;
    }}
    div[data-testid="stPills"] button[aria-pressed="true"] {{
        background-color: {AZUL_ESCURO} !important;
        color: {BRANCO} !important;
        border-color: {AZUL_ESCURO} !important;
    }}
    div[data-testid="stPills"] button:hover {{
        border-color: {AZUL_ESCURO} !important;
    }}

    /* Abas (st.tabs) com destaque em Azul Escuro */
    button[data-baseweb="tab"][aria-selected="true"] {{
        color: {AZUL_ESCURO} !important;
        font-weight: 700 !important;
    }}
    div[data-baseweb="tab-highlight"] {{
        background-color: {AZUL_ESCURO} !important;
    }}

    .badge-vibe {{
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 999px;
        background-color: {AZUL_AGUA};
        color: {BRANCO};
        margin-bottom: 4px;
    }}

    div[data-testid="stVerticalBlock"] button[kind="secondary"] {{
        background-color: {AZUL_AGUA};
        color: {BRANCO};
        border: none;
    }}
    div[data-testid="stVerticalBlock"] button[kind="secondary"]:hover {{
        background-color: #18a9d9;
        color: {BRANCO};
    }}

    div.stButton > button[kind="primary"] {{
        background-color: {AZUL_ESCURO};
        color: {BRANCO};
        border: none;
        font-weight: 600;
    }}
    div.stButton > button[kind="primary"]:hover {{
        background-color: #002151;
        color: {BRANCO};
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
        color: {AZUL_ESCURO};
    }}

    .winner-tag {{
        font-size: 0.9rem;
        font-weight: 700;
        color: {AZUL_AGUA};
    }}

    [data-testid="stAlert"] {{
        background-color: rgba(27, 189, 243, 0.05);
        border-color: {AZUL_AGUA};
        color: {CINZA_TEXTO};
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

# Bloqueio leve de botão direito e atalhos comuns de cópia
components.html(
    """
    <script>
    const parentDoc = window.parent.document;
    parentDoc.addEventListener('contextmenu', event => event.preventDefault());
    parentDoc.addEventListener('keydown', function(e) {
        if ((e.ctrlKey || e.metaKey) && (e.key === 'c' || e.key === 'C' || e.key === 'u' || e.key === 'U')) {
            e.preventDefault();
        }
    });
    </script>
    """,
    height=0,
    width=0,
)

# Base completa de destinos
DESTINOS = [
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
]

# Inicialização de estado
if "pessoas" not in st.session_state:
    st.session_state.pessoas = 2
if "tempo_max" not in st.session_state:
    st.session_state.tempo_max = 3.0
if "orcamento_max" not in st.session_state:
    st.session_state.orcamento_max = 300
if "destino_ativo" not in st.session_state:
    st.session_state.destino_ativo = None


def voltar_inicio():
    st.session_state.destino_ativo = None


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
            "🏠 QuickRolê! (Início)",
            key="btn_top_home",
            on_click=voltar_inicio,
            use_container_width=True,
        )

        st.divider()

        custos = calcular_custos(destino, st.session_state.pessoas)

        st.markdown(
            f"<span class='badge-vibe'>{destino['vibe']}</span>"
            f"<h2 style='margin:0; color:{AZUL_ESCURO};'>{destino['nome']}</h2>"
            f"<p style='margin:0 0 12px 0; font-size:0.95rem; opacity:0.9;'>📍
