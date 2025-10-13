import streamlit as st
from utils import logo, config_page

logo()
config_page("Início", "🏠")

col1, col2, col3 = st.columns([1.5,0.2, 1])
with col1:
    st.markdown("""<style> .spaced {margin-top: 80px;}</style>""", unsafe_allow_html=True) 
    st.markdown('<div class="spaced">', unsafe_allow_html=True)
    st.title("Plataforma de Audiodescrição")
    st.subheader("Tornando o conteúdo audiovisual um pouco mais acessível para pessoas com deificiência visual, para começar insira a URL que deseja assistir e nós fazemos o trabalho de gerar a audiodescrição para você.")
    st.page_link("pages/2_Aplicação.py", label="Vamos começar?", icon="👉")
with col3:
    st.markdown("""<style> .img {margin-top: 50px;}</style>""", unsafe_allow_html=True) 
    st.markdown('<div class="img">', unsafe_allow_html=True)
    st.image("imagem_fundo.jpg", width=500)
