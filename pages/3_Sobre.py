import streamlit as st
from utils import logo, config_page

logo()
config_page("Sobre", "ℹ️")

def conteudo():
    col1, col2 = st.columns(2)
    with col1:
        st.title("Sobre o Projeto")
        st.subheader("Nosso Objetivo")
        st.markdown('''
        Nosso projeto tem como principal objetivo promover a acessibilidade digital para pessoas com deficiência visual, por meio do desenvolvimento de uma plataforma de audiodescrição. Essa ferramenta busca tornar conteúdos audiovisuais — como vídeos, imagens e materiais educacionais — mais acessíveis, oferecendo descrições em áudio que detalham os elementos visuais e contextuais presentes nas mídias.
        
        A proposta surgiu a partir da observação das barreiras enfrentadas por pessoas cegas ou com baixa visão ao consumir conteúdos na internet, em especial em ambientes educacionais e de entretenimento. A ausência de recursos acessíveis limita a autonomia e o acesso à informação, impactando diretamente a inclusão digital e social.
        ''')
    with col2:
        st.image("imagem_fundo.jpg")

def db_contato():
    return None

def forms():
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
def main():
    conteudo()
    db_contato()
    forms()
  
__main__ = main()
    