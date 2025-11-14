import streamlit as st
from rembg import remove
from PIL import Image
import io

st.title("🧥 Cabide Invisível - Provador Virtual")

uploaded_file = st.file_uploader("Envie uma foto da roupa", type=["jpg", "jpeg", "png"])

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Imagem original", use_container_width=True)

    # Remove o fundo e o cabide
    with st.spinner("Removendo fundo e cabide..."):
        img_bytes = io.BytesIO()
        image.save(img_bytes, format="PNG")
        result = remove(img_bytes.getvalue())
        output = Image.open(io.BytesIO(result))

    st.image(output, caption="Roupa no cabide invisível", use_container_width=True)
    st.download_button("Baixar imagem", result, file_name="cabide_invisivel.png")

    #No terminal (onde está seu arquivo app.py), digite: streamlit run app.py
    # Pressione Win + R, digite cmd ou powershell, e aperte Enter.
    # Digite no terminal: cd "C:\Users\arauj\OneDrive\Documentos\Cabide"
    # Rode o aplicativo com Streamlit - Agora execute: python -m streamlit run app.py

