import streamlit as st
from pathlib import Path

ruta_imagen = Path(__file__).resolve().parent.parent / "img" / "imagen_01.jpeg"

# Centra la imagen usando columnas
izq, centro, der = st.columns([3,1, 3])

with centro:
    st.image(str(ruta_imagen), width="stretch")

st.markdown("<h1 style='text-align: center;'>Sistema de Control de Empresas de Seguridad Privada</h1>", unsafe_allow_html=True)

with st.container(border=True):
    st.title(f"👋 ¡Bienvenido, {st.session_state['usuario']}!")
    st.markdown("Desde el menú lateral podés acceder a los reportes del sistema.")