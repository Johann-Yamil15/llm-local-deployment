import streamlit as st
import ollama

# 1. Configuración de la página
st.set_page_config(page_title="Chat Local IA", layout="centered")
st.title("Asistente Local con Llama 3.1")
st.write("Esta es una interfaz web conectada a un modelo LLM ejecutándose 100% en tu máquina local.")

# 2. Inicializar el historial de chat en la memoria de la sesión
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# 3. Mostrar el historial de mensajes en la pantalla
for mensaje in st.session_state.mensajes:
    with st.chat_message(mensaje["role"]):
        st.markdown(mensaje["content"])

# 4. Capturar el texto ingresado por el usuario
if prompt := st.chat_input("Escribe tu pregunta aquí..."):
    
    # Mostrar el mensaje del usuario en la interfaz
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Guardar el mensaje del usuario en el historial
    st.session_state.mensajes.append({"role": "user", "content": prompt})

    # 5. Generar y mostrar la respuesta del asistente (Llama 3.1)
    with st.chat_message("assistant"):
        with st.spinner("Generando respuesta..."):
            try:
                # Llamada a la API local de Ollama enviando todo el historial
                respuesta = ollama.chat(model='llama3.1:latest', messages=st.session_state.mensajes)
                texto_respuesta = respuesta['message']['content']
                st.markdown(texto_respuesta)
                
                # Guardar la respuesta del asistente en el historial
                st.session_state.mensajes.append({"role": "assistant", "content": texto_respuesta})
            
            except Exception as e:
                st.error(f"Error de conexión: Asegúrate de que Ollama esté ejecutándose. Detalle: {e}")