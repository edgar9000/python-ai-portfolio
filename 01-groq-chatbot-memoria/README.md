# 🤖 Chatbot CLI con Memoria Conversacional (Groq API + Llama 3.1)

Un chatbot interactivo por consola en Python que utiliza el motor de inferencia de ultra-alta velocidad de **Groq** y el modelo **Llama 3.1 8B Instant** de Meta, manteniendo memoria conversacional durante toda la sesión.

---

## 🇪🇸 Descripción en Español

### 📌 Sobre el Proyecto
Este proyecto demuestra cómo conectar el SDK oficial de **OpenAI** a la infraestructura de **Groq** redirigiendo el `base_url`. Esto permite aprovechar la velocidad extrema de las unidades LPU de Groq manteniendo la flexibilidad del ecosistema estándar de OpenAI.

El script gestiona una conversación interactiva en consola (*CLI*) conservando el historial de mensajes (`messages list`), permitiendo que el modelo recuerde el contexto de turnos anteriores.

### 🚀 Características Clave
* **Inferencia Ultrarrápida:** Potenciado por las LPUs de Groq y el modelo `llama-3.1-8b-instant`.
* **Memoria Conversacional:** Mantiene el contexto de la charla en memoria dinámicamente mediante una lista acumulativa de roles (`system`, `user`, `assistant`).
* **Sostenibilidad y Estándar:** Usa la librería oficial `openai` adaptada a la API de Groq vía `base_url="https://api.groq.com/openai/v1"`.
* **Seguridad de Credenciales:** Manejo explícito de variables de entorno mediante `python-dotenv` para proteger tu API Key.

---

### 🛠️ Requisitos e Instalación

#### 1. Clonar el repositorio y navegar a la carpeta
```bash
cd python-ai-portfolio/01-groq-chatbot-memoria
```

#### 2. Instalar dependencias
Instala las librerías necesarias ejecutando:
```bash
pip install openai python-dotenv
```

#### 3. Configurar la API Key (`.env`)
Obtén una clave gratuita en [Groq Cloud Console](https://console.groq.com/). Luego, crea un archivo `.env` en la raíz de esta carpeta con el siguiente contenido:

```env
GROQ_API_KEY=tu_api_key_aqui
```

---

### 🏃‍♂️ Guía de Uso

Ejecuta el script principal desde tu terminal:

```bash
python main.py
```

1. Escribe tu consulta o mensaje y presiona **Enter**.
2. La IA responderá manteniendo el contexto de lo que hablaste anteriormente.
3. Para finalizar la sesión, escribe **`salir`** y presiona **Enter**.

---

### 🔍 Explicación Técnica del Código

1. **Carga y Validación de Entorno:**
   ```python
   load_dotenv()
   api_key = os.getenv("GROQ_API_KEY")
   ```
   Garantiza que la API Key esté presente antes de intentar inicializar el cliente de la API.

2. **Redirección del SDK de OpenAI a Groq:**
   ```python
   client = OpenAI(
       base_url="https://api.groq.com/openai/v1",
       api_key=api_key
   )
   ```
   Redirige las llamadas del cliente estándar de OpenAI hacia los servidores de Groq.

3. **Estructura de Memoria Conversacional:**
   ```python
   messages = [{"role": "system", "content": "Eres un asistente de chat con memoria."}]
   ```
   En cada interacción del bucle `while True`:
   * Se agrega la entrada del usuario: `messages.append({"role": "user", "content": user_input})`.
   * Se envía todo el historial acumulado al modelo `llama-3.1-8b-instant`.
   * Se añade la respuesta de la IA al historial: `messages.append({"role": "assistant", "content": ai_response})`.

---

<br>

# 🇬🇧 Groq API CLI Chatbot with Memory (Llama 3.1)

An interactive Python command-line chatbot leveraging **Groq's** high-speed inference engine and Meta's **Llama 3.1 8B Instant** model, featuring full session-based conversational memory.

---

## 🇬🇧 English Description

### 📌 Project Overview
This project demonstrates how to connect the official **OpenAI** Python SDK to **Groq's** infrastructure by overriding the `base_url`. This approach combines Groq's LPU-powered speed with the industry-standard OpenAI API interface.

The script runs an interactive command-line interface (CLI) that maintains full dialogue context (`messages list`) across multi-turn interactions.

### 🚀 Key Features
* **Ultra-Fast Inference:** Powered by Groq LPUs running `llama-3.1-8b-instant`.
* **Conversational Memory:** Retains multi-turn dialogue context by appending messages (`system`, `user`, `assistant`) dynamically.
* **OpenAI SDK Compatibility:** Uses the standard `openai` library redirected via `base_url="https://api.groq.com/openai/v1"`.
* **Secure Credential Management:** Utilizes `python-dotenv` for loading API keys securely outside of version control.

---

### 🛠️ Prerequisites & Installation

#### 1. Navigate to the project directory
```bash
cd python-ai-portfolio/01-groq-chatbot-memoria
```

#### 2. Install Dependencies
Install the required packages using `pip`:
```bash
pip install openai python-dotenv
```

#### 3. Environment Setup (`.env`)
Obtain an API key from [Groq Cloud Console](https://console.groq.com/). Create a `.env` file in the project folder with:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

### 🏃‍♂️ Usage

Run the chatbot script from your terminal:

```bash
python main.py
```

1. Type your prompt and press **Enter**.
2. The AI will respond while retaining previous conversation details.
3. Type **`salir`** to end the session.

---

### 🔍 Code Architecture & Walkthrough

1. **Environment Loading & Validation:**
   Uses `python-dotenv` to fetch `GROQ_API_KEY` securely from `.env` before client initialization.

2. **OpenAI Client Re-routing:**
   By configuring `base_url="https://api.groq.com/openai/v1"`, the `OpenAI()` client points directly to Groq's API endpoints.

3. **Memory Append Loop:**
   Maintains state across iterations by maintaining a `messages` array:
   * Appends user input with `role: "user"`.
   * Sends full conversation array to `client.chat.completions.create()`.
   * Appends assistant output with `role: "assistant"` for context preservation.
