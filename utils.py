import streamlit as st

def logo():
    # Aplicando css para ajustar a logo no sidebar
    st.markdown("""
        <style>
        [data-testid="stSidebar"] img {
            margin-top: 10px;
            margin-left: 10px;
        }
        </style>
    """, unsafe_allow_html=True)

    # Exibe a logo nativa do Streamlit
    st.logo(
        "imagem_fundo.jpg",
        size="large",
        icon_image="imagem_fundo.jpg"
    )

# Configuração da página, titulo, ícone, tamanho padrao da página e itens do menu
# Depois substituir os links do menu
def config_page(title, icon):
    st.set_page_config(
        page_title=title,
        page_icon=icon,
        layout="wide",
        menu_items={
            'Get Help': 'https://globo.com',
            'Report a bug': 'https://globo.com',
            'About': 'https://globo.com'
        }
    )

# Sidebar customizada
# Pagelink são os botoes de navegação, o link, o texto, o icone e o tooltip
def sidebar():
    with st.sidebar:
        st.page_link("1_Inicio.py", label="Início", icon="🏠", help="Clique para ir para a página inicial")
        st.page_link("pages/2_Aplicação.py", label="Aplicação", icon="🎬", help="Clique para ir para a página de aplicação")
        st.page_link("pages/3_Sobre.py", label="Sobre", icon="ℹ️", help="Clique para ir para a página sobre")

    # Aplicando css para esconder o menu nativo do streamlit e customizar os botões
    st.markdown("""
        <style>
        [data-testid="stSidebarNav"] {display: none !important;}
        </style>
    """, unsafe_allow_html=True)

    # Customizando os botões do sidebar
    st.markdown("""
        <style>
        /* Customizar os botões */
        section[data-testid="stSidebar"] a {
            font-size: 20px !important;      /* aumenta o tamanho do texto */
            padding: 2px 5px !important;   /* aumenta o espaço interno */
            gap: 15px !important;            /* espaço entre ícone e texto */
            border-radius: 12px !important;
        }
        </style>
        """, unsafe_allow_html=True)