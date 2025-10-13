import streamlit as st
from utils import logo, config_page

logo()
config_page("Aplicação", "🎬")

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("passo.png", width=1000)
# Funçãoo que cria um campo de input para o usuário inserir a URL do vídeo
# Preciso inserir uma filtragem para aceitar URLS especificas
def obter_url_do_usuario_interno(): # Renomeado para evitar conflito e indicar que é interna
    url_input = st.text_input("Inserir URL do vídeo", placeholder="Ex: https://www.youtube.com/watch?v=...", key="url_input")
    return url_input

# Função que vai exibir o vídeo na tela enquanto exibe a audio descrição
def exibir_video_carregado_interno(url):
    try:
        st.header("Visualização do vídeo")
        st.video(url)
    except:
        st.info("Insira uma URL começarmos.")

def exibir_audio_descricao_interno(audio_descricao):
    try:
        st.header("Audiodescrição")
        st.audio(audio_descricao)
        st.text_area("Transcrição da Audiodescrição", value=None, height=370)
    except:
        st.info("A audiodescrição será exibida aqui.")

url_do_video = obter_url_do_usuario_interno()

col1, col2 = st.columns(2)
with col1:
    exibir_audio_descricao_interno(url_do_video)
with col2:
    exibir_video_carregado_interno(url_do_video) 