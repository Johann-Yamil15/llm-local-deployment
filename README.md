# Implementación Local de LLM con Interfaz Web (Ollama y Streamlit)

Este proyecto consiste en una prueba de concepto interactiva diseñada para ejecutar y consultar modelos de Machine Learning (específicamente Grandes Modelos de Lenguaje o LLMs) mediante una interfaz web local, garantizando la privacidad de los datos utilizando Ollama y Python.

---

## Requisitos Previos

Para ejecutar este proyecto, es necesario contar con los siguientes componentes instalados en el sistema:

1. **Python 3.8 o superior**
2. **Ollama** (Debe estar en ejecución en segundo plano)
3. **Modelo Llama 3.1** descargado en la instancia local de Ollama

Verifique los modelos disponibles con:

```cmd
ollama list
```

---

## Instalación y Configuración

Los siguientes pasos describen la configuración del entorno de desarrollo en un entorno Windows utilizando PowerShell.

### 1. Acceso al directorio del proyecto

Abra la terminal (PowerShell) y navegue hasta la raíz del proyecto:

```powershell
cd C:\Users\USUARIO\prueba-ml-ollama
```

### 2. Creación del entorno virtual

Se requiere el uso de un entorno virtual para aislar las dependencias del proyecto:

```powershell
python -m venv venv
```

### 3. Activación del entorno virtual

```powershell
venv\Scripts\activate
```

> **Nota:** El indicador `(venv)` aparecerá al inicio de la línea de comandos confirmando su activación.

### 4. Instalación de dependencias

Instale las bibliotecas necesarias mediante el archivo `requirements.txt`:

```powershell
pip install -r requirements.txt
```

---

## Ejecución del Proyecto

Con el entorno virtual activado, las dependencias instaladas y Ollama en ejecución, inicie la aplicación web:

```powershell
streamlit run app.py
```

---

## Resultados de la Ejecución

El comando anterior iniciará un servidor local y abrirá automáticamente su navegador web (usualmente en `http://localhost:8501`).

La interfaz permite:

* Interactuar con el modelo mediante una ventana de chat
* Mantener el historial y contexto de la conversación
* Visualizar respuestas generadas de forma progresiva (**streaming**)

---

## Ejecución Alternativa (Modo Consola)

También puede ejecutar una prueba directa sin interfaz web:

```powershell
python prueba_ollama.py
```

### Ejemplo de salida

```text
Iniciando prueba con Llama 3.1 local...

Pregunta: ¿Puedes explicarme qué es el Machine Learning en una sola frase?
--------------------------------------------------
Respuesta del modelo:
El machine learning es una rama de la inteligencia artificial que permite a los sistemas aprender a partir de datos y mejorar su rendimiento sin ser programados explícitamente.
```

---

## Estructura del Proyecto

* `app.py` → Interfaz web desarrollada con Streamlit
* `prueba_ollama.py` → Script de prueba en consola
* `requirements.txt` → Dependencias del proyecto
* `.gitignore` → Exclusión de archivos innecesarios
* `README.md` → Documentación del proyecto

---

## Notas Adicionales

* Asegúrese de que el servicio de **Ollama** esté activo antes de ejecutar la aplicación
* El modelo **Llama 3.1** debe estar previamente descargado
* Este proyecto está diseñado para funcionar completamente en local (sin uso de APIs externas)

---
