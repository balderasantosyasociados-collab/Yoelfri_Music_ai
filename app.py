import streamlit as st

st.set_page_config(
    page_title="Yoelfri Music AI",
    page_icon="🎵",
    layout="centered"
)

st.title("🎵 Yoelfri Music AI")
st.write("Generador y asistente musical impulsado por IA.")

# Formulario de ejemplo basado en tu proyecto
with st.form("music_form"):
    prompt = st.text_area(
        "Describe la canción, género o letra que deseas crear:",
        placeholder="Ej: Una bachata romántica con guitarra acústica y ritmo suave..."
    )
    genero = st.selectbox("Género musical", ["Bachata", "Reggaetón", "Pop", "Merengue", "Lo-Fi", "Otro"])
    submitted = st.form_submit_button("Generar música")

if submitted:
    if prompt:
        st.success(f"Procesando tu solicitud en género **{genero}**...")
        st.info(f"Prompt recibido: {prompt}")
        # Aquí conectarás tu API o lógica de generación musical
    else:
        st.warning("Por favor, escribe una descripción antes de generar.")
