# Importação das bibliotecas
import streamlit as st
from utils import logo, config_page, sidebar

# Importando o logo e a configuranção da página
logo()
config_page("Início", "🏠")
sidebar()

# Criei 3 colunas, foi uma das formas que encontrei para organizar e ajustar o conteúdo na página inicial
col1, col2, col3 = st.columns([1.5,0.2, 1])
# Coluna 1 - Título, texto e botão
with col1:
    # Título e texto da página inicial, usei markdown para formatar o texto com html e css, pois o streamlit é mais limitado nesse quesito
    # H1 para o título com margem em cima e tamanho da fonte maior
    # P para o texto com tamanho da fonte maior e espaçamento entre linhas menor para melhorar a leitura
    st.markdown("""
        <h1 style='margin-top: 80px; font-size:60px;'>Plataforma de Audiodescrição</h1>
        <p style='font-size:30px; line-height:1'>Sabe aquela cena importante que todo mundo comenta? Ou aquele detalhe no cenário que muda tudo na história? Com a nossa plataforma, você não fica de fora.
        <br><br>
        Nós criamos uma narração especial que descreve tudo o que acontece na tela, de um sorriso sutil a uma grande cena de ação. 
        <br><br>       
        O seu trabalho é só um: colar o link do vídeo que você ama e se preparar para a pipoca. Nós cuidamos do resto!<br><br></p>
    """, unsafe_allow_html=True)
    # Botão que redireciona para a página de aplicação
    st.page_link(page="pages/2_Aplicação.py", 
                 label="Ir para Aplicação", 
                 icon="👉",
                 help="Clique para ir para a página de aplicação")

# Coluna 2 - Usei como espaçamento

# Coluna 3 - Colocar uma imagem decorativa, algo agradavel, usei I.A pra fazer essa, talvez seja melhor trocar depois
with col3:
    # Usei o markdown para adicionar uma margem em cima da imagem e deixei a imagem com a função nativa do streamlit
    st.markdown("""<style> .img {margin-top: 100px;}</style>""", unsafe_allow_html=True) 
    st.markdown('<div class="img">', unsafe_allow_html=True)
    # A imagem está atualmente na pasta raiz, depois posso criar uma pasta com as imagens usadas, aqui só colocar o caminho relativo e o tamanho
    st.image("imagem_fundo.jpg", width=500)



