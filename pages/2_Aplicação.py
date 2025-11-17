# Importação das bibliotecas e funções
import streamlit as st
import os
import subprocess
import whisper
from utils import logo, config_page, sidebar

# Importando o logo e a configuranção da página
logo()
config_page("Aplicação", "🎬")
sidebar()

os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\ffmpeg-8.0-essentials_build\ffmpeg-8.0-essentials_build\bin"

# Caminhos
video_path = r"C:\Users\fabin\OneDrive\Desktop\Nova pasta\videos\FunnyDog.mp4"     
audio_output = r"C:\Users\fabin\OneDrive\Desktop\Nova pasta\audios\video_audio.wav"
frames_folder = r"C:\Users\fabin\OneDrive\Desktop\Nova pasta\frames"         
transcript_output = r"C:\Users\fabin\OneDrive\Desktop\Nova pasta\transcripts\video_transcript.txt"
extract_every_seconds = 1

os.makedirs(os.path.dirname(audio_output), exist_ok=True)
os.makedirs(frames_folder, exist_ok=True)
os.makedirs(os.path.dirname(transcript_output), exist_ok=True)

# Extração de áudio do mp4 com ffmpeg
def extract_audio(video_path, audio_output):
    print("🎧 Extracting audio...")
    command = [
        "ffmpeg",
        "-i", video_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        audio_output,
        "-y"
    ]
    subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Transcrição de aúdio com o Whisper
def transcribe_audio(audio_output, transcript_output):
    model = whisper.load_model("base")
    result = model.transcribe(audio_output)

    with open(transcript_output, "w", encoding="utf-8") as f:
        f.write(result["text"])

    return result["text"]


# Extração de frames
def extract_frames(video_path, frames_folder):
    command = [
        "ffmpeg",
        "-i", video_path,
        "-vf", f"fps=1/{extract_every_seconds}",
        os.path.join(frames_folder, "frame_%04d.jpg"),
        "-y"
    ]
    subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

# Usei 3 colunas para centralizar a imagem que explica os passos
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("passo.png", width=1000)

# Funçãoo que cria um campo de input para o usuário inserir a URL do vídeo
# Preciso inserir uma filtragem para aceitar URLS especificas
def obter_url_do_usuario_interno():
    return st.text_input(
        "Inserir URL do vídeo",
        placeholder="Ex: https://meuservidor.com/video.mp4",
        key="url_input"
    )

# Função que vai exibir o vídeo na tela enquanto exibe a audio descrição
def exibir_video_carregado_interno(url):
    st.header("Visualização do vídeo")
    if url:
        st.video(url, width=300)
    else:
        st.info("Insira uma URL válida.")

# Função que exibe a audio descrição e a transcrição
def exibir_audio_descricao_interno(audio_file, transcript):
    st.header("Audiodescrição")
    
    if audio_file:
        st.audio(audio_file)

    st.text_area(
        "Transcrição da Audiodescrição",
        value=transcript if transcript else "",
        height=370
    )

url_do_video = obter_url_do_usuario_interno()

processar = st.button("Gerar Audiodescrição")

audio_file = None
transcript_text = ""

if processar:
    with st.spinner("Extraindo áudio..."):
        extract_audio(video_path, audio_output)

    with st.spinner("Transcrevendo com Whisper..."):
        transcript_text = transcribe_audio(audio_output, transcript_output)

    with st.spinner("Extraindo frames..."):
        extract_frames(video_path, frames_folder)

    st.success("🎉 Audiodescrição gerada com sucesso!")

    audio_file = audio_output


col1, col2 = st.columns(2)
with col1:
    exibir_audio_descricao_interno(audio_file, transcript_text)
with col2:
    exibir_video_carregado_interno(url_do_video)