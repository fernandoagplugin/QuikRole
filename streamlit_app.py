import pandas as pd
import streamlit as st

st.set_page_config(page_title="QuickRolê!", page_icon="🚗", layout="wide")

st.title("🚗 QuickRolê!")
st.caption(
    "Bate-volta sem perrengue: logística real, tempo de estrada e custo por"
    " experiência."
)

# Base inicial de destinos saindo de São Paulo
DESTINOS = [
    {
        "nome": "Praia de Paúba",
        "regiao": "Litoral Norte (São Sebastião)",
        "vibe": "Praia & Mar",
        "distancia_km": 175,
        "tempo_horas": 2.6,
        "pedagio_ida_volta": 34.40,
        "estacionamento": 40.00,
        "alimentacao_pessoa": 85.00,
        "extra_pessoa": 30.00,
        "rodovia": "Ayrton Senna + Tamoios + Rio-Santos",
        "alerta": (
            "Trecho de serra e pista simples na Rio-Santos; saia antes das 6h30."
        ),
        "dica_ouro": (
            "Vagas na rua acabam cedo; estacione perto do canto esquerdo e"
            " caminhe até Maresias pela trilha rápida."
        ),
        "plano_b": (
            "Almoço caiçara coberto no centrinho de Maresias (5 min de carro)."
        ),
        "roteiro": [
            "06h15 - Saída de SP para pegar a Tamoios livre",
            "08h50 - Chegada em Paúba e café na padaria local",
            "09h30 - Praia tranquila e mar calmo",
            "13h00 - Almoço PF caiçara pé na areia",
            "16h00 - Início do retorno antes do pico da serra",
        ],
    },
    {
        "nome": "Praia do Guaiúba",
        "regiao": "Litoral Sul (Guarujá)",
        "vibe": "Praia & Mar",
        "distancia_km": 95,
        "tempo_horas": 1.6,
        "pedagio_ida_volta": 73.60,
        "estacionamento": 35.00,
        "alimentacao_pessoa": 75.00,
        "extra_pessoa": 25.00,
        "rodovia": "Imigrantes + Piaçaguera",
        "alerta": (
            "Pedágio alto na Imigrantes, mas acesso muito rápido sem precisar"
            " cruzar toda a ilha."
        ),
        "dica_ouro": (
            "Por ser uma enseada fechada, tem poucas ondas e clima familiar;"
            " evite chegar após 9h30 em dias de sol."
        ),
        "plano_b": (
            "Passeio no Aquário Acqua Mundo ou restaurantes cobertos na Enseada."
        ),
        "roteiro": [
            "07h00 - Saída de SP pela Imigrantes",
            "08h35 - Chegada no Guaiúba e montagem na areia",
            "12h30 - Almoço nos quiosques da orla",
            "15h30 - Caminhada até o mirante",
            "16h30 - Retorno para SP antes do fluxo pesado da serra",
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
            "Subida de serra com curvas fechadas no trecho final; atenção à"
            " neblina no fim da tarde."
        ),
        "dica_ouro": (
            "Excelente alternativa mais vazia e barata que Campos do Jordão a"
            " poucos km de distância."
        ),
        "plano_b": (
            "Roteiro gastronômico de trutas, fondues e cervejarias artesanais"
            " cobertas."
        ),
        "roteiro": [
            "07h30 - Saída de SP pela Ayrton Senna",
            "10h00 - Pico Agudo para vista panorâmica",
            "12h30 - Almoço especializado em truta na cidade",
            "14h30 - Jardim dos Pinhais Ecco Parque",
            "17h00 - Café colonial e retorno tranquilo",
        ],
    },
    {
        "nome": "São Roque (Roteiro do Vinho)",
        "regiao": "Interior / Metropolitana",
        "vibe": "Interior & Gastronomia",
        "distancia_km": 68,
        "tempo_horas": 1.2,
        "pedagio_ida_volta": 24.80,
        "estacionamento": 15.00,
        "alimentacao_pessoa": 120.00,
        "extra_pessoa": 40.00,
        "rodovia": "Raposo Tavares ou Castello Branco",
        "alerta": (
            "Trânsito lento dentro da Estrada do Vinho entre 12h e 15h aos"
            " domingos."
        ),
        "dica_ouro": (
            "Faça a degustação nas vinícolas menores pela manhã e deixe o"
            " almoço para depois das 14h."
        ),
        "plano_b": (
            "Todo o roteiro funciona perfeitamente com chuva (vinícolas,"
            " restaurantes e lojas)."
        ),
        "roteiro": [
            "08h30 - Saída de SP pela Castello Branco",
            "09h45 - Primeira parada em vinícola para degustação",
            "12h00 - Passeio pela Fazenda Angolana",
            "14h00 - Almoço português/italiano na Estrada do Vinho",
            "16h30 - Compras de alcachofras/vinhos e volta para SP",
        ],
    },
    {
        "nome": "Paranapiacaba",
        "regiao": "ABC / Serra do Mar",
        "vibe": "Trilha & Cultura",
        "distancia_km": 60,
        "tempo_horas": 1.2,
        "pedagio_ida_volta": 0.00,
        "estacionamento": 25.00,
        "alimentacao_pessoa": 65.00,
        "extra_pessoa": 40.00,
        "rodovia": "Anchieta + Índio Tibiriçá (ou Trem Turístico)",
        "alerta": (
            "Neblina densa costuma baixar após 14h; leve casaco corta-vento"
            " mesmo no verão."
        ),
        "dica_ouro": (
            "Sem pedágio! Para trilhas na mata atlântica é obrigatório"
            " contratar monitor local na entrada."
        ),
        "plano_b": (
            "Museu Castelo, Clube União Lyra-Serrano e cafés históricos na parte"
            " baixa."
        ),
        "roteiro": [
            "08h00 - Saída de SP",
            "09h15 - Chegada na vila inglesa e café da manhã",
            "10h00 - Trilha guiada ou tour histórico ferroviário",
            "13h00 - Almoço caseiro na vila",
            "15h30 - Fotos na passarela com neblina e retorno",
        ],
    },
]

# Sidebar - Parâmetros do usuário
with st.sidebar:
    st.header("⚙️ Seu Rolê")
    pessoas = st.slider("Quantas pessoas vão?", 1, 5, 2)
    consumo_km_l = st.number_input("Consumo do carro (km/L)", 5.0, 20.0, 11.0, 0.5)
    preco_gasolina = st.number_input("Preço combustível (R$/L)", 3.0, 9.0, 6.10, 0.10)
    st.divider()
    vibe_filtro = st.multiselect(
        "Vibe do passeio",
        options=sorted(list(set(d["vibe"] for d in DESTINOS))),
        default=sorted(list(set(d["vibe"] for d in DESTINOS))),
    )
    tempo_max = st.slider("Tempo máximo de estrada (horas)", 1.0, 4.0, 3.0, 0.5)
    orcamento_max = st.slider("Orçamento máx. por pessoa (R$)", 100, 500, 300, 25)


# Cálculo dinâmico por destino
def calcular_custos(d):
    km_total = d["distancia_km"] * 2
    custo_combustivel = (km_total / consumo_km_l) * preco_gasolina
    custo_fixo_carro = custo_combustivel + d["pedagio_ida_volta"] + d["estacionamento"]
    custo_variavel_total = (d["alimentacao_pessoa"] + d["extra_pessoa"]) * pessoas
    total_geral = custo_fixo_carro + custo_variavel_total
    por_pessoa = total_geral / pessoas
    return {
        "km_total": km_total,
        "combustivel": custo_combustivel,
        "fixo_carro": custo_fixo_carro,
        "total_geral": total_geral,
        "por_pessoa": por_pessoa,
    }


# Filtragem
resultados = []
for d in DESTINOS:
    c = calcular_custos(d)
    if (
        d["vibe"] in vibe_filtro
        and d["tempo_horas"] <= tempo_max
        and c["por_pessoa"] <= orcamento_max
    ):
        resultados.append({**d, **c})

tab1, tab2 = st.tabs(["🧭 Explorar & Raio-X", "⚔️ Batalha de Destinos"])

with tab1:
    if not resultados:
        st.warning(
            "Nenhum destino encontrado com esses filtros. Aumente o orçamento"
            " ou tempo de estrada na barra lateral!"
        )
    else:
        st.subheader(f"{len(resultados)} opções ideais para hoje")
        for item in resultados:
            with st.container(border=True):
                col1, col2, col3, col4 = st.columns([2.2, 1, 1, 1])
                col1.markdown(f"### {item['nome']}")
                col1.caption(f"📍 {item['regiao']} • {item['vibe']}")
                col2.metric("Estrada (ida)", f"{item['tempo_horas']:.1f} h", f"{item['distancia_km']} km")
                col3.metric("Por Pessoa", f"R$ {item['por_pessoa']:.2f}")
                col4.metric("Total Grupo", f"R$ {item['total_geral']:.2f}")

                with st.expander("🔍 Ver Raio-X Logístico, Custos e Roteiro Hora a Hora"):
                    c_a, c_b = st.columns(2)
                    with c_a:
                        st.markdown("**💰 Detalhamento de Custos (Ida e Volta)**")
                        st.write(f"- Combustível ({item['km_total']} km): **R$ {item['combustivel']:.2f}**")
                        st.write(f"- Pedágios: **R$ {item['pedagio_ida_volta']:.2f}**")
                        st.write(f"- Estacionamento: **R$ {item['estacionamento']:.2f}**")
                        st.write(f"- Alimentação + Extras ({pessoas}x): **R$ {(item['alimentacao_pessoa'] + item['extra_pessoa']) * pessoas:.2f}**")
                        st.info(f"💡 **Dica de Ouro:** {item['dica_ouro']}")
                    with c_b:
                        st.markdown("**⏱️ Cronograma Anti-Perrengue**")
                        for passo in item["roteiro"]:
                            st.write(f"• {passo}")
                        st.warning(f"⚠️ **Alerta:** {item['alerta']}")
                        st.success(f"🌧️ **Plano B (Chuva):** {item['plano_b']}")

with tab2:
    st.subheader("Compare 2 destinos lado a lado")
    nomes = [d["nome"] for d in DESTINOS]
    c_sel1, c_sel2 = st.columns(2)
    escolha1 = c_sel1.selectbox("Destino A", nomes, index=0)
    escolha2 = c_sel2.selectbox("Destino B", nomes, index=1)

    d1 = next(d for d in DESTINOS if d["nome"] == escolha1)
    d2 = next(d for d in DESTINOS if d["nome"] == escolha2)
    c1, c2 = calcular_custos(d1), calcular_custos(d2)

    df_comp = pd.DataFrame({
        "Critério": [
            "Região",
            "Vibe",
            "Tempo de Estrada (ida)",
            "Distância Ida e Volta",
            "Combustível + Pedágio",
            "Custo por Pessoa",
            "Custo Total do Grupo",
            "Rodovia Principal",
        ],
        d1["nome"]: [
            d1["regiao"],
            d1["vibe"],
            f"{d1['tempo_horas']:.1f} h",
            f"{c1['km_total']} km",
            f"R$ {c1['combustivel'] + d1['pedagio_ida_volta']:.2f}",
            f"R$ {c1['por_pessoa']:.2f}",
            f"R$ {c1['total_geral']:.2f}",
            d1["rodovia"],
        ],
        d2["nome"]: [
            d2["regiao"],
            d2["vibe"],
            f"{d2['tempo_horas']:.1f} h",
            f"{c2['km_total']} km",
            f"R$ {c2['combustivel'] + d2['pedagio_ida_volta']:.2f}",
            f"R$ {c2['por_pessoa']:.2f}",
            f"R$ {c2['total_geral']:.2f}",
            d2["rodovia"],
        ],
    })
    st.table(df_comp)
