import streamlit as st
from datetime import date
import json
import os

st.set_page_config(page_title="Recomendador de Experiencias", page_icon="🎒", layout="centered")

st.title("🎒 Recomendador de Experiencias Turísticas en España")
st.markdown("Completa tus datos para recibir recomendaciones personalizadas:")

# Inputs de usuario

# 1. Número de participantes (desplegable)
participants = st.selectbox("👥 Número de participantes", [1, 2, 3, 4, 5])

# 2. Precio máximo en euros (slider)
price = st.slider("💶 Precio máximo dispuesto a pagar (€)", min_value=50, max_value=1500, value=750, step=10)

# 3. Edad
age = st.number_input("🎂 Edad", min_value=18, max_value=100, value=30)

# 4. País de procedencia
paises = [
    "Austria", "Bélgica", "Canadá", "Dinamarca", "Finlandia", "Francia", "Alemania", 
    "Italia", "Países Bajos", "Noruega", "Polonia", "España", "Suecia", "Suiza", 
    "Reino Unido", "Estados Unidos"
]
country = st.selectbox("🌍 País de procedencia", paises)

# 5. Idioma preferido (uno solo)
idiomas = [
    "Español", "Inglés", "Francés", "Alemán", "Italiano", "Neerlandés", "Sueco", 
    "Finlandés", "Noruego", "Polaco"
]
preferred_language = st.selectbox("🗣️ Idioma preferido", idiomas)

# 6. Segmento (traducido al español)
segments = [
    "Viajero Solo", "Grupo", "Pareja", "Individual", "Cultural", "Amigos", "Aventura", 
    "Senior", "Familia", "Económico", "Lujo", "Juventud", "Negocios"
]
segment = st.selectbox("👤 Segmento de cliente", segments)

# 7. Duración de la experiencia
duration = st.slider("⏳ Duración deseada (horas)", 1, 8, 2)

# 8. Idiomas soportados (hasta 3)
supported_languages = st.multiselect("🌐 Idiomas soportados en la experiencia (elige hasta 3)", idiomas, max_selections=3)

# 9. Valoración media mínima
avg_rating = st.slider("⭐ Valoración media mínima", 1.0, 5.0, 4.0, step=0.5)

# 10. Número mínimo de reseñas (slider)
review_count = st.slider("📝 Número mínimo de reseñas", min_value=0, max_value=5000, value=10, step=10)

# 11. Fecha de la experiencia
booking_date = st.date_input("📅 Fecha deseada para la experiencia", min_value=date.today())


# Botón de predicción y guardado

if st.button("🔮 Obtener recomendación"):
    preferencias = {
        "Participants": participants,
        "Max Price (€)": price,
        "Age": age,
        "Country": country,
        "Preferred Language": preferred_language,
        "Segment": segment,
        "Duration (hours)": duration,
        "Supported Languages": supported_languages,
        "Min Avg Rating": avg_rating,
        "Min Review Count": review_count,
        "Booking Date": booking_date.strftime("%d-%m-%Y")
    }

    st.subheader("✅ Tus datos introducidos")
    st.write(preferencias)

    # Guardar en JSON
    file_path = "preferencias_clientes.json"

    # Si el archivo existe, cargar y añadir
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    data.append(preferencias)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    st.success("📂 Preferencias guardadas en 'preferencias_clientes.json'")

    
    # ⚠️ Ejemplo de salida ficticia (luego se conecta al modelo)
    st.subheader("🎉 Experiencia recomendada (demo)")
    st.success("Ruta cultural en Barcelona 🏛️")



# Chatbot

st.sidebar.markdown("💬 **Chat con ayuda**")

# Inicializar historial SOLO para la sesión actual
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [{"Bot": "Hazme cualquier pregunta para poder ayudarte"}]

# Mostrar historial de esta sesión como estilo WhatsApp
for msg in st.session_state.chat_history:
    if "Usuario" in msg:
        st.sidebar.markdown(
            f"<div style='text-align:right; background:#70CBF4; padding:6px; border-radius:8px; margin:3px; max-width:80%;'>🙋‍♂️ {msg['Usuario']}</div>",
            unsafe_allow_html=True
        )
    elif "Bot" in msg:
        st.sidebar.markdown(
            f"<div style='text-align:left; background:#F23A41; color:black; padding:6px; border-radius:8px; margin:3px; max-width:80%;'>🤖 {msg['Bot']}</div>",
            unsafe_allow_html=True
        )

# Función para enviar mensaje
def send_message():
    chat_input = st.session_state.chat_input.strip()
    if chat_input:
        # Añadir mensaje al historial de la sesión
        st.session_state.chat_history.append({"Usuario": chat_input})

        # Guardar también en JSON global
        chat_file = "chat_clientes.json"
        if os.path.exists(chat_file):
            with open(chat_file, "r", encoding="utf-8") as f:
                chats = json.load(f)
        else:
            chats = []
        chats.append({"Usuario": chat_input})
        with open(chat_file, "w", encoding="utf-8") as f:
            json.dump(chats, f, indent=4, ensure_ascii=False)

        # Vaciar campo de entrada
        st.session_state.chat_input = ""

# Campo de entrada con evento on_change
st.sidebar.text_input("Escribe tu mensaje aquí", key="chat_input", on_change=send_message)