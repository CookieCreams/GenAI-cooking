import streamlit as st
import google.generativeai as genai
from PIL import Image
import os
from dotenv import load_dotenv

# Config
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-flash-latest')

st.set_page_config(page_title="Chef LVM", page_icon="🍳")

st.title("👨‍🍳 Chef LVM Vision")
st.write("Identifiez vos restes et créez des recettes magiques.")

# Interface
img_file = st.file_uploader("Prenez une photo...", type=['jpg', 'jpeg', 'png'])

if img_file:
    img = Image.open(img_file)
    st.image(img, caption="Photo du frigo", use_container_width=True)
    
    # Bouton d'action
    if st.button("🪄 Générer une recette"):
        with st.spinner("L'IA examine vos ingrédients..."):
            try:
                prompt = """
                Analyse cette image de frigo/placard.
                1. Liste les ingrédients que tu vois.
                2. Propose une recette simple et rapide.
                3. Donne les instructions étape par étape.
                Réponds en français avec des emojis.
                """
                response = model.generate_content([prompt, img])
                
                st.subheader("📝 Analyse & Recette")
                st.markdown(response.text)
                st.balloons() # Petite animation pour fêter ça !
                
            except Exception as e:
                st.error(f"Oups, l'IA a eu un petit creux : {e}")