# Importação das bibliotecas e funções
import streamlit as st
from utils import logo, config_page, sidebar

# Importando o logo e a configuranção da página
logo()
config_page("Sobre", "ℹ️")
sidebar()

# Usei 3 colunas para organizar o conteúdo, a primeira vai ficar um texto para explicar sobre o projeto, a gente, oq queremos etc, a segunda é um espaçamento e a terceira uma imagem, pode ser uma foto nossa ou algo relacionado
col1, col2, col3 = st.columns([1.5,0.2, 0.8])
# Coluna 1 - Texto
with col1:
    # título e texto da página sobre, usei markdown para formatar o texto com html e css, pois o streamlit é mais limitado nesse quesito
    # Deixei formado assim para ficar mais facil de editar depois
    st.markdown("""
    <h1 style='font-size:50px;'>Sobre Nós</h1>
    <h2 style='font-size:30px;'>
                Apresentação</h2>
                    <p style='font-size:20px; line-height:1'>Sabe aquela cena importante que todo mundo comenta? Ou aquele detalhe no cenário que muda tudo na história? Com a nossa plataforma, você não fica de fora.
    <h2 style='font-size:30px;'>
                Propósito</h2>
                    <p style='font-size:20px; line-height:1'>Sabe aquela cena importante que todo mundo comenta? Ou aquele detalhe no cenário que muda tudo na história? Com a nossa plataforma, você não fica de fora.
    <h2 style='font-size:30px;'>
                Outros</h2>
                    <p style='font-size:20px; line-height:1'>Sabe aquela cena importante que todo mundo comenta? Ou aquele detalhe no cenário que muda tudo na história? Com a nossa plataforma, você não fica de fora.            
                </p>
    """, unsafe_allow_html=True)
# Coluna 2 - Usei como espaçamento
# Coluna 3 - Imagem
with col3:
    # Usei o markdown para adicionar uma margem em cima da imagem e deixei a imagem com a função nativa do streamlit
    st.markdown("""<style> .img {margin-top: 50px;}</style>""", unsafe_allow_html=True) 
    st.markdown('<div class="img">', unsafe_allow_html=True)
    # A imagem está atualmente na pasta raiz, depois posso criar uma pasta com as imagens usadas, aqui só colocar o caminho relativo e o tamanho
    st.image("imagem_fundo.jpg")

# Acredito que seja útil um formulario de contato
# Mexer nele se concordarem em colocar
st.title("Entre em contato")
with st.form("Entre em contato", 
            clear_on_submit=True, 
            enter_to_submit=True, 
            border=False):
    nome = st.text_input("Nome")
    email = st.text_input("Email")
    mensagem = st.text_area("Mensagem")
    submitted = st.form_submit_button("Enviar")
    if submitted:
        st.success("Mensagem enviada com sucesso!")

    