import streamlit as st

def logo():
    st.logo("imagem_fundo.jpg", size="large", icon_image="imagem_fundo.jpg")

def config_page(title, icon):
    st.set_page_config(
        page_title=title,
        page_icon=icon,
        layout="wide",
        menu_items={
            'Get Help': 'https://www.extremelycoolapp.com/help',
            'Report a bug': "https://www.extremelycoolapp.com/bug",
            'About': "# This is a header. This is an *extremely* cool app!"
        }
    )