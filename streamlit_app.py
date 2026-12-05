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
AZUL_ESCURO = "#002F6C"  # Cor de 'QUICK'
AZUL_AGUA = "#1BBDF3"    # Cor do pino/traço do logo
BRANCO = "#FFFFFF"
CINZA_TEXTO = "rgba(0, 0, 0, 0.75)"

# Parâmetro padrão realista: média de carro Flex na estrada (R$/km)
CUSTO_KM_FLEX = 0.52

# CSS Mobile-First + Cores do Logo
st.markdown(
    f"""
    <style>
    .block-container {
        padding-top: 1.1rem !important;
        padding-bottom: 2.8rem !important;
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
        max-width: 540px !important;
    }
    [data-testid="collapsedControl"] {display: none;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Trava de seleção de texto e toque longo */
    body, .stApp, .stMarkdown, p, h1, h2, h3, h4, li, span, div {
        -webkit-user-select: none !important;
        -moz-user-select: none !important;
        -ms-user-select: none !important;
        user-select: none !important;
        -webkit-touch-callout: none !important;
    }

    /* --- Ajuste de Cores dos Elementos --- */

    /* Estilo do Badge de Vibe (agora usa Azul Água) */
    .badge-vibe {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 999px;
        background-color: {AZUL_AGUA}; /* Fundo Azul Água */
        color: {BRANCO};              /* Texto Branco */
        margin-bottom: 4px;
    }

    /* Estilo do botão de Voltar e Home no topo (agora usa Azul Água) */
    div[data-testid="stVerticalBlock"] button[kind="secondary"] {
        background-color: {AZUL_AGUA};
        color: {BRANCO};
        border: none;
    }
    div[data-testid="stVerticalBlock"] button[kind="secondary"]:hover {
        background-color: #18a9d9; /* Um tom mais escuro no hover */
        color: {BRANCO};
    }

    /* Estilo do Botão Primário (Rodapé - agora usa Azul Escuro) */
    div.stButton > button[kind="primary"] {
        background-color: {AZUL_ESCURO}; /* Fundo Azul Escuro */
        color: {BRANCO};                /* Texto Branco */
        border: none;
        font-weight: 600;
    }
    div.stButton > button[kind="primary"]:hover {
        background-color: #002151; /* Tom mais escuro no hover */
        color: {BRANCO};
    }

    /* Estilo das métricas (labels e values) */
    [data-testid="stMetricLabel"] {
        color: {CINZA_TEXTO};
        font-size: 0.8rem;
    }
    [data-testid="stMetricValue"] {
        color: {AZUL_ESCURO};
    }

    /* Estilo das setas de melhor opção (Batalha) */
    .winner-tag {
        font-size: 0.9rem;
        font-weight: 700;
        color: {AZUL_AGUA}; /* Usa Azul Água */
    }
    
    /* Estilo do alerta de atenção (agora usa borda e ícone Azul Escuro) */
    [data-testid="stAlert"] {
        background-color: rgba(27, 189, 243, 0.05);
        border-color: {AZUL_AGUA};
        color: {CINZA_TEXTO};
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# Bloqueio leve de botão direito e atalhos de cópia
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
        "alerta": (
            "Trecho de serra e pista simples na Rio-Santos; saia antes das 6h30."
        ),
        "dica_ouro": (
            "Vagas na rua acabam cedo; estacione perto do canto esquerdo e"
            " caminhe até Maresias pela trilha rápida."
        ),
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
        "alerta": (
            "Pedágio alto na Imigrantes, mas acesso rápido sem cruzar a ilha."
        ),
        "dica_ouro": (
            "Enseada fechada com poucas ondas; evite chegar após 9h30 em dias"
            " de sol."
        ),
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
        "alerta": (
            "Subida de serra sinuosa no trecho final; atenção à neblina à"
            " tarde."
        ),
        "dica_ouro": (
            "Mais vazia e barata que Campos do Jordão a poucos km de distância."
        ),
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
        "dica_ouro": (
            "Deguste nas vinícolas menores de manhã e almoce após as 14h."
        ),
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
            "09h45 • Deg
