import streamlit as st

st.set_page_config(
    page_title="QuickRolê!",
    page_icon="🚗",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# CSS Mobile-First para visual de App Nativo
st.markdown(
    """
    <style>
    /* Reduz margens excessivas no topo e laterais para celular */
    .block-container {
        padding-top: 1.2rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 0.9rem !important;
        padding-right: 0.9rem !important;
        max-width: 540px !important;
    }
    /* Esconde botão da sidebar e menu padrão poluído */
    [data-testid="collapsedControl"] {display: none;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Cards de métricas compactos lado a lado mesmo no celular */
    .kpi-row {
        display: flex;
        justify-content: space-between;
        gap: 8px;
        margin: 10px 0 6px 0;
    }
    .kpi-box {
        flex: 1;
        background-color: rgba(128, 128, 128, 0.08);
        border-radius: 10px;
        padding: 8px 6px;
        text-align: center;
    }
    .kpi-label {
        font-size: 0.72rem;
        opacity: 0.75;
        margin-bottom: 2px;
    }
    .kpi-value {
        font-size: 1.02rem;
        font-weight: 700;
    }
    .badge-vibe {
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 2px 9px;
        border-radius: 999px;
        background-color: rgba(255, 75, 75, 0.12);
        color: #ff4b4b;
        margin-bottom: 4px;
    }
    .winner-tag {
        font-size: 0.75rem;
        font-weight: 700;
        color: #09ab3b;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Cabeçalho compacto
st.markdown("## 🚗 QuickRolê!")
st.caption("Bate-volta sem perrengue: tempo real de estrada e custo por pessoa.")

# Base de destinos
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
        "alerta": (
            "Serra e pista simples na Rio-Santos; saia antes das 6h30."
        ),
        "dica_ouro": (
            "Vagas na rua acabam cedo; estacione no canto esquerdo e vá"
            " caminhando até Maresias pela trilha rápida."
        ),
        "plano_b": "Almoço caiçara coberto no centrinho de Maresias (5 min).",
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
        "alerta": (
            "Pedágio alto na Imigrantes, mas acesso rápido sem cruzar a ilha."
        ),
        "dica_ouro": (
            "Enseada fechada com poucas ondas; evite chegar após 9h30 em dias"
            " de sol."
        ),
        "plano_b": "Aquário Acqua Mundo ou restaurantes cobertos na Enseada.",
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
        "alerta": (
            "Subida de serra sinuosa no trecho final; atenção à neblina à"
            " tarde."
        ),
        "dica_ouro": (
            "Mais vazia e barata que Campos do Jordão a poucos km de distância."
        ),
        "plano_b": "Roteiro de trutas, fondues e cervejarias cobertas.",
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
        "alerta": "Trânsito lento na Estrada do Vinho entre 12h e 15h.",
        "dica_ouro": (
            "Deguste nas vinícolas menores de manhã e almoce após as 14h."
        ),
        "plano_b": "100% aproveitável com chuva (vinícolas e restaurantes).",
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
        "alerta": "Neblina densa após 14h; leve corta-vento mesmo no verão.",
        "dica_ouro": (
            "Zero pedágio! Trilhas na mata exigem monitor local na entrada."
        ),
        "plano_b": "Museu Castelo, Clube Lyra-Serrano e cafés históricos.",
        "roteiro": [
            "08h00 • Saída de SP",
            "09h15 • Café da manhã na vila inglesa",
            "10h00 • Trilha guiada ou tour ferroviário",
            "13h00 • Almoço caseiro na vila",
            "15h30 • Fotos na passarela e retorno",
        ],
    },
]

# Inicializa estado padrão
if "pessoas" not in st.session_state:
    st.session_state.pessoas = 2
if "tempo_max" not in st.session_state:
    st.session_state.tempo_max = 3.0
if "orcamento_max" not in st.session_state:
    st.session_state.orcamento_max = 300

# Painel de filtros no topo (acessível com 1 toque no celular)
resumo_filtro = (
    f"⚙️ Filtros & Carro • {st.session_state.pessoas} pess. • até"
    f" {st.session_state.tempo_max:.1f}h • R$ {st.session_state.orcamento_max}/pess"
)
with st.expander(resumo_filtro, expanded=False):
    c1, c2 = st.columns(2)
    pessoas = c1.number_input("Pessoas", 1, 6, key="pessoas")
    tempo_max = c2.slider("Estrada máx. (h)", 1.0, 4.0, step=0.5, key="tempo_max")

    orcamento_max = st.slider(
        "Orçamento máx. por pessoa (R$)", 100, 500, step=25, key="orcamento_max"
    )
    c3, c4 = st.columns(2)
    consumo_km_l = c3.number_input("Consumo (km/L)", 5.0, 20.0, 11.0, 0.5)
    preco_gasolina = c4.number_input("Combustível (R$/L)", 3.0, 9.0, 6.10, 0.10)

# Filtro rápido por Vibe em pílulas (sem abrir teclado no celular!)
todas_vibes = sorted(list(set(d["vibe"] for d in DESTINOS)))
vibe_selecionada = st.pills(
    "Qual a vibe de hoje?",
    options=todas_vibes,
    selection_mode="multi",
    default=todas_vibes,
)


def calcular_custos(d):
    km_total = d["distancia_km"] * 2
    combustivel = (km_total / consumo_km_l) * preco_gasolina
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


resultados = []
for d in DESTINOS:
    c = calcular_custos(d)
    vibes_ativas = vibe_selecionada if vibe_selecionada else todas_vibes
    if (
        d["vibe"] in vibes_ativas
        and d["tempo_horas"] <= tempo_max
        and c["por_pessoa"] <= orcamento_max
    ):
        resultados.append({**d, **c})

tab1, tab2 = st.tabs(["🧭 Explorar Rolês", "⚔️ Batalha 1x1"])

with tab1:
    if not resultados:
        st.warning(
            "Nenhum rolê coube nesses filtros. Toque em **Filtros & Carro** lá"
            " em cima para ajustar!"
        )
    else:
        st.caption(f"Mostrando **{len(resultados)}** opções dentro do seu perfil:")
        for item in resultados:
            with st.container(border=True):
                st.markdown(
                    f"<span class='badge-vibe'>{item['vibe']}</span>"
                    f"<h4 style='margin:0;'>{item['nome']}</h4>"
                    f"<p style='margin:0; font-size:0.82rem; opacity:0.75;'>📍 {item['regiao']}</p>",
                    unsafe_allow_html=True,
                )

                # Linha de 3 KPIs que nunca quebra feio no mobile
                st.markdown(
                    f"""
                    <div class="kpi-row">
                        <div class="kpi-box">
                            <div class="kpi-label">⏱️ Estrada</div>
                            <div class="kpi-value">{item['tempo_horas']:.1f}h</div>
                        </div>
                        <div class="kpi-box">
                            <div class="kpi-label">💸 Por pessoa</div>
                            <div class="kpi-value">R$ {item['por_pessoa']:.0f}</div>
                        </div>
                        <div class="kpi-box">
                            <div class="kpi-label">👥 Grupo ({pessoas}x)</div>
                            <div class="kpi-value">R$ {item['total_geral']:.0f}</div>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                with st.expander("🔍 Abrir Raio-X & Roteiro"):
                    st.markdown("**💰 Quanto vai cada coisa (ida e volta)**")
                    st.write(
                        f"• Gasolina ({item['km_total']} km): **R$ {item['combustivel']:.2f}**\n"
                        f"• Pedágios: **R$ {item['pedagio_ida_volta']:.2f}**\n"
                        f"• Estacionamento: **R$ {item['estacionamento']:.2f}**\n"
                        f"• Comida + Extras ({pessoas}x): **R$ {(item['alimentacao_pessoa'] + item['extra_pessoa']) * pessoas:.2f}**"
                    )
                    st.divider()
                    st.markdown("**⏱️ Roteiro Anti-Perrengue**")
                    for passo in item["roteiro"]:
                        st.write(passo)
                    st.info(f"💡 **Dica de ouro:** {item['dica_ouro']}")
                    st.warning(f"⚠️ **Atenção:** {item['alerta']}")
                    st.success(f"🌧️ **Plano B (Chuva):** {item['plano_b']}")

with tab2:
    nomes = [d["nome"] for d in DESTINOS]
    col_a, col_b = st.columns(2)
    esc1 = col_a.selectbox("Opção A", nomes, index=0)
    esc2 = col_b.selectbox("Opção B", nomes, index=1)

    d1 = next(d for d in DESTINOS if d["nome"] == esc1)
    d2 = next(d for d in DESTINOS if d["nome"] == esc2)
    c1, c2 = calcular_custos(d1), calcular_custos(d2)

    # Veredito automático no topo
    mais_barato = d1["nome"] if c1["por_pessoa"] < c2["por_pessoa"] else d2["nome"]
    mais_rapido = d1["nome"] if d1["tempo_horas"] < d2["tempo_horas"] else d2["nome"]
    st.info(
        f"🏆 **Mais econômico:** {mais_barato}  \n"
        f"⚡ **Mais perto:** {mais_rapido}"
    )

    # Cards comparativos verticais amigáveis para mobile
    for titulo, val1, val2, melhor in [
        ("💸 Custo por pessoa", f"R$ {c1['por_pessoa']:.0f}", f"R$ {c2['por_pessoa']:.0f}", 1 if c1["por_pessoa"] < c2["por_pessoa"] else 2),
        ("⏱️ Tempo de estrada", f"{d1['tempo_horas']:.1f}h ({d1['distancia_km']} km)", f"{d2['tempo_horas']:.1f}h ({d2['distancia_km']} km)", 1 if d1["tempo_horas"] < d2["tempo_horas"] else 2),
        ("🛣️ Gasolina + Pedágio", f"R$ {c1['combustivel'] + d1['pedagio_ida_volta']:.0f}", f"R$ {c2['combustivel'] + d2['pedagio_ida_volta']:.0f}", 1 if (c1["combustivel"] + d1["pedagio_ida_volta"]) < (c2["combustivel"] + d2["pedagio_ida_volta"]) else 2),
    ]:
        with st.container(border=True):
            st.caption(titulo)
            ca, cb = st.columns(2)
            ca.markdown(f"**{d1['nome']}**  \n{val1} {'✅' if melhor == 1 else ''}")
            cb.markdown(f"**{d2['nome']}**  \n{val2} {'✅' if melhor == 2 else ''}")
