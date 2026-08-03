# 🎭 API REST de Análisis de Sentimiento en Español (FastAPI + Hugging Face)

Un microservicio web **RESTful** de Inteligencia Artificial desarrollado en Python que expone un modelo de Procesamiento del Lenguaje Natural (NLP) especializado en **Análisis de Sentimientos en Idioma Español**. 

El proyecto incluye el servidor backend construido con **FastAPI** y un **Cliente interactivo de consola (CLI)** para realizar pruebas en tiempo real.

---

## 🇪🇸 Especificación del Modelo de IA

> ⚠️ **Nota Importante:** Este servicio está configurado específicamente para procesar e interpretar texto en **Español**.

Utiliza la red neuronal **`pysentimiento/robertuito-sentiment-analysis`**, un modelo basado en RoBERTa optimizado y entrenado con corpus de texto en español (redes sociales, opiniones y comentarios).

El modelo clasifica las frases en tres categorías de sentimientos:
* **`POS`**: Positivo
* **`NEG`**: Negativo
* **`NEU`**: Neutral

---

## 🚀 Características Principales

* **Servidor Asíncrono con FastAPI:** Alto rendimiento y tiempos de respuesta en milisegundos.
* **Patrón de Carga Eficiente (Singleton):** El modelo de IA se carga en la memoria RAM una sola vez al arrancar el servidor, optimizando el consumo de recursos.
* **Validación de Datos con Pydantic:** Estructura rígida de entrada (`Request Body`) para evitar errores en las peticiones.
* **Cliente CLI Interactivo:** Script secundario con bucle interactivo que consume el servicio mediante la librería `requests`.
* **Documentación Automática (Swagger UI):** Interfaz gráfica interactiva generada automáticamente por FastAPI.

---

## 🛠️ Requisitos Previos e Instalación

### 1. Clonar el repositorio y entrar a la carpeta del proyecto
```bash
cd python-ai-portfolio/02-fastapi-sentiment-analysis
```

### 2. Instalar dependencias
Asegúrate de tener instaladas todas las librerías necesarias ejecutando:

```bash
pip install fastapi uvicorn transformers torch pydantic requests
```

| Librería | Propósito |
| :--- | :--- |
| **`fastapi`** | Framework backend para construir la API REST. |
| **`uvicorn`** | Servidor web ASGI para ejecutar FastAPI. |
| **`transformers`** | Carga y manejo de modelos de Hugging Face. |
| **`torch`** | Motor de redes neuronales (PyTorch) para ejecutar el modelo. |
| **`pydantic`** | Validación y tipado fuerte de datos. |
| **`requests`** | Cliente HTTP para consumir la API desde el script CLI. |

---

## 🏃‍♂️ Guía de Ejecución

Para probar el proyecto completo necesitas tener **dos terminales abiertas**:

### Paso 1: Iniciar el Servidor Backend (Terminal 1)
Ejecuta el archivo del servidor:

```bash
python fastapi-sentiment-analysis.py
```
*(El servidor comenzará a escuchar en `http://127.0.0.1:8000` y descargará el modelo la primera vez que se ejecute).*

### Paso 2: Ejecutar el Cliente Interactivo (Terminal 2)
En una segunda terminal, ejecuta el script del cliente para empezar a enviar frases en español:

```bash
python client.py
```

Escribe cualquier frase en español para analizar su sentimiento. Escribe `salir` o `exit` para finalizar la sesión.

---

## 🌐 Pruebas mediante Swagger UI

También puedes probar la API desde tu navegador web sin necesidad del cliente CLI:
1. Con el servidor corriendo, abre tu navegador e ingresa a: **`http://127.0.0.1:8000/docs`**
2. Haz clic en el endpoint **`POST /analyze`**.
3. Presiona **Try it out**, ingresa un JSON de prueba como:
   ```json
   {
     "text": "Me encanta la velocidad de procesamiento de esta API."
   }
   ```
4. Haz clic en **Execute** para ver la respuesta del modelo en tiempo real.

---

<br>

# 🇬🇧 Spanish Sentiment Analysis REST API (FastAPI + Hugging Face)

An AI-powered **RESTful** web microservice built with Python that exposes a Natural Language Processing (NLP) model specialized in **Spanish Sentiment Analysis**. 

The project includes the backend server built with **FastAPI** and an **interactive CLI client** for real-time testing.

---

## 🇪🇸 AI Model Specifications

> ⚠️ **Important Notice:** This service is specifically fine-tuned to process and analyze text written in **Spanish**.

It utilizes the **`pysentimiento/robertuito-sentiment-analysis`** neural network, a RoBERTa-based model trained on Spanish text corpora (social media, reviews, and comments).

The model classifies text into three sentiment labels:
* **`POS`**: Positive
* **`NEG`**: Negative
* **`NEU`**: Neutral

---

## 🚀 Key Features

* **Asynchronous Server with FastAPI:** High performance with millisecond response times.
* **Efficient Loading Pattern (Singleton-like):** The AI model is loaded into RAM once upon server startup, preventing memory overhead per request.
* **Data Validation with Pydantic:** Strict Request Body validation to enforce payload integrity.
* **Interactive CLI Client:** Secondary Python script featuring a continuous input loop that communicates with the API via `requests`.
* **Auto-generated Documentation (Swagger UI):** Interactive API documentation automatically provided by FastAPI.

---

## 🛠️ Prerequisites & Installation

### 1. Navigate to the project directory
```bash
cd python-ai-portfolio/02-fastapi-sentiment-analysis
```

### 2. Install Dependencies
Install all required Python packages:

```bash
pip install fastapi uvicorn transformers torch pydantic requests
```

| Library | Purpose |
| :--- | :--- |
| **`fastapi`** | Backend framework to build the REST API. |
| **`uvicorn`** | ASGI web server to run FastAPI. |
| **`transformers`** | Hugging Face pipelines for model loading and inference. |
| **`torch`** | PyTorch deep learning backend engine. |
| **`pydantic`** | Data validation and type safety. |
| **`requests`** | HTTP library used by the CLI client to consume the API. |

---

## 🏃‍♂️ Usage Guide

Running the full application requires **two active terminal windows**:

### Step 1: Start the Backend Server (Terminal 1)
Run the main server script:

```bash
python fastapi-sentiment-analysis.py
```
*(The server will listen on `http://127.0.0.1:8000` and download the model weights automatically during the initial run).*

### Step 2: Run the Interactive Client (Terminal 2)
In a second terminal window, run the client script to send Spanish sentences in real-time:

```bash
python client.py
```

Enter any sentence in Spanish to analyze its sentiment. Type `salir` or `exit` to quit.

---

## 🌐 Testing via Swagger UI

You can also test the API through a browser interface:
1. While the server is running, navigate to: **`http://127.0.0.1:8000/docs`**
2. Click on the **`POST /analyze`** endpoint.
3. Click **Try it out** and enter a JSON payload:
   ```json
   {
     "text": "Esta herramienta facilita mucho la integración de modelos de IA."
   }
   ```
4. Click **Execute** to view the model's response and confidence score.
