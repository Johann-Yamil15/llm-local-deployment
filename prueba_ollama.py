import ollama

def probar_modelo():
    print("Iniciando prueba con Llama 3.1 local...\n")
    
    modelo = 'llama3.1:latest'
    mensaje = "¿Puedes explicarme qué es el Machine Learning en una sola frase?"

    print(f"Pregunta: {mensaje}")
    print("-" * 50)
    
    try:
        respuesta = ollama.chat(model=modelo, messages=[
            {
                'role': 'user',
                'content': mensaje,
            },
        ])
        
        print("Respuesta del modelo:")
        print(respuesta['message']['content'])
        
    except Exception as e:
        print(f"Ocurrió un error: {e}")
        print("Asegúrate de que la aplicación Ollama esté abierta y ejecutándose en segundo plano.")

if __name__ == "__main__":
    probar_modelo()