import streamlit as st
from datetime import datetime

# ==========================================
# CONFIGURAÇÃO DO SITE
# ==========================================
st.set_page_config(
    page_title="Empreendedorismo | Raissa Vitoria",
    page_icon="🚀",
    layout="wide"
)

# ==========================================
# ESTILO VISUAL E CORES PERSONALIZADAS
# ==========================================
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0F172A;
        color: #F8FAFC;
    }
    [data-testid="stSidebar"] {
        background-color: #1E293B;
        border-right: 1px solid #334155;
    }
    h1 {
        color: #FBBF24 !important;
    }
    h2, h3 {
        color: #38BDF8 !important;
    }
    .stButton > button, .stFormSubmitButton > button {
        background-color: #F59E0B;
        color: #0F172A;
        font-weight: bold;
        border-radius: 8px;
        border: none;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        background-color: #FBBF24;
        color: #0F172A;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ==========================================
# INFORMAÇÕES DO PROJETO
# ==========================================
NOME_SITE = "🚀 Empreendedorismo na Prática"
DESCRICAO = (
    "Empreender é transformar sonhos em realidade. Aqui você encontra dicas práticas, "
    "estratégias e inspiração para construir um negócio que faz a diferença. Vamos fazer acontecer!"
)

BASE_IMG = "https://picsum.photos"

POSTS = [
    {
        "titulo": "💡 Como começar a empreender com o que você já tem",
        "autor": "Raissa Vitoria",
        "categoria": "Primeiros Passos",
        "texto": (
            "Muita gente acha que precisa de muito dinheiro para abrir um negócio, mas dá para começar bem simples. "
            "O importante é dar o primeiro passo usando o que você já sabe fazer, seja vendendo algum doce, "
            "fazendo artesanato ou divulgando um serviço na internet. Comece pequeno, peça opinião para quem comprar "
            "e vá ajustando aos poucos. Ninguém começa sabendo tudo!"
        ),
        "imagem": BASE_IMG + "/seed/empreender1/800/350"
    },
    {
        "titulo": "💰 5 erros que todo iniciante deve evitar no começo",
        "autor": "Raissa Vitoria",
        "categoria": "Finanças",
        "texto": (
            "Quando a gente está começando, é normal cometer alguns deslizes, mas dá para evitar os principais logo de cara:\n\n"
            "1. Misturar o dinheiro pessoal com o dinheiro das vendas.\n"
            "2. Não anotar o que entra e o que sai (mesmo os valores pequenos).\n"
            "3. Copiar exatamente o que todo mundo faz sem dar o seu toque especial.\n"
            "4. Desistir nos primeiros dias em que não aparecer cliente.\n"
            "5. Ter vergonha de divulgar o próprio trabalho para amigos e nas redes sociais."
        ),
        "imagem": BASE_IMG + "/seed/dinheiro2026/800/350"
    },
    {
        "titulo": "📱 Como usar a internet para conseguir os primeiros clientes",
        "autor": "Raissa Vitoria",
        "categoria": "Marketing Digital",
        "texto": (
            "Hoje em dia, você não precisa alugar uma loja física para começar a vender. "
            "Com um perfil bem arrumado no Instagram, um WhatsApp organizado ou até um site simples como este, já dá para alcançar muita gente. "
            "Mostre os bastidores do que você faz, poste fotos bonitas do seu trabalho e converse de verdade com quem chama no direct. "
            "As pessoas gostam de comprar de quem passa confiança e carinho pelo que faz."
        ),
        "imagem": BASE_IMG + "/seed/empreender3/800/350"
    }
]

# ==========================================
# CABEÇALHO
# ==========================================
st.title(NOME_SITE)
st.write(DESCRICAO)
st.info("✨ **Dica do dia:** Feito é melhor que perfeito. Comece hoje com o que você tem!")
st.divider()

# ==========================================
# MENU DE NAVEGAÇÃO
# ==========================================
with st.sidebar:
    st.header("📌 Menu")
    pagina = st.radio(
        "Escolha uma página:",
        ["🏠 Início", "👩‍💻 Sobre", "✉️ Contato"]
    )
    st.divider()
    st.success("Projeto Final 2026\n\nGRACE ICMC USP")

# ==========================================
# PÁGINA INICIAL
# ==========================================
if pagina == "🏠 Início":
    st.header("Bem-vindo ao meu site!")
    st.write(
        "Criei este espaço para compartilhar ideias e ajudar quem quer começar a empreender, "
        "mas ainda não sabe muito bem por onde dar o primeiro passo."
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Foco", value="Começar do Zero", delta="Sem medo")
    with col2:
        st.metric(label="Organização", value="Finanças em Dia", delta="Passo a passo")
    with col3:
        st.metric(label="Divulgação", value="Redes Sociais", delta="Primeiros clientes")

    st.divider()
    st.subheader("📚 Publicações")
    pesquisa = st.text_input("🔍 Pesquisar publicações:")

    for i, post in enumerate(POSTS):
        if pesquisa.lower() in post["titulo"].lower():
            with st.container(border=True):
                st.caption(f"🏷️ {post['categoria']}  |  ✍️ Por {post['autor']}")
                st.subheader(post["titulo"])
                st.write(post["texto"])
                if post["imagem"]:
                    st.image(post["imagem"], use_container_width=True)
                if st.button("👏 Gostei dessa dica!", key=f"like_{i}"):
                    st.toast("Obrigada pelo apoio! 🚀")

# ==========================================
# PÁGINA SOBRE
# ==========================================
elif pagina == "👩‍💻 Sobre":
    st.header("Sobre o projeto")
    st.write(
        "Este site é o meu projeto final do Curso de Programação Web para Meninas "
        "(GRACE - ICMC USP), onde juntei o que aprendi de programação com um tema que eu gosto muito: empreendedorismo."
    )

    st.subheader("🎯 Objetivo")
    st.write(
        "Trazer dicas simples, diretas e reais para motivar jovens e iniciantes a tirarem suas ideias do papel "
        "e começarem o próprio negócio sem medo."
    )

    st.subheader("🙋‍♀️ Sobre a autora")
    st.write(
        "Oi! Meu nome é Raissa Vitoria. Fiz este projeto para colocar em prática tudo o que aprendi nas aulas "
        "e mostrar que a tecnologia também é uma ótima ferramenta para quem quer empreender."
    )

# ==========================================
# PÁGINA CONTATO
# ==========================================
elif pagina == "✉️ Contato":
    st.header("Entre em contato")
    st.write("Quer tirar alguma dúvida, mandar uma sugestão de tema ou contar sobre a sua ideia? Me manda uma mensagem aqui:")

    with st.form("formulario_contato"):
        nome = st.text_input("Nome")
        email = st.text_input("E-mail")
        mensagem = st.text_area("Mensagem")
        enviar = st.form_submit_button("Enviar mensagem 🚀")

        if enviar:
            if nome and email and mensagem:
                st.success(
                    "Mensagem enviada com sucesso! Obrigada pelo contato."
                )
            else:
                st.warning("Preencha todos os campos antes de enviar.")

# ==========================================
# RODAPÉ
# ==========================================
st.divider()
st.caption(
    f"© {datetime.now().year} | Desenvolvido por Raissa Vitoria"
)
