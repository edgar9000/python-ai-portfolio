# 🎸 Valeton GP-200 RAG Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-vector--store-orange)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama%203.3%2070B-F55036)

Un asistente conversacional que responde preguntas sobre el manual del procesador de efectos **Valeton GP-200**, usando una arquitectura RAG (Retrieval-Augmented Generation) 100% local en la parte de embeddings, expuesta como API con FastAPI, con generación de respuestas vía la API de Groq.

**Language / Idioma:** [🇪🇸 Español](#-español) · [🇬🇧 English](#-english)

---

## 🇪🇸 Español

### Qué hace este proyecto

El sistema lee el manual del GP-200 en PDF, lo divide en fragmentos, genera representaciones vectoriales (embeddings) de cada fragmento y las guarda en una base de datos vectorial local (ChromaDB). Esa lógica de búsqueda y generación de respuestas se expone como una API REST con FastAPI. Cuando haces una pregunta desde el cliente de terminal, este le hace un request HTTP a la API, que busca los fragmentos más relevantes del manual y se los pasa a un modelo de lenguaje (Llama 3.3 70B vía Groq) para que genere una respuesta basada únicamente en ese contexto real — no en lo que el modelo "cree" saber sobre pedales de efectos en general.

### Arquitectura

```
manual_gp200.pdf
      │
      ▼
 ingest.py  ──►  chunking (800 caracteres, solapamiento 150)
      │              │
      │              ▼
      │      embeddings locales (HuggingFace, multilingüe)
      │              │
      │              ▼
      └────────►  ChromaDB (./chroma_db)
                       │
                       ▼  (similarity_search, k=n_resultados)
     app.py  ◄─────────┘
      │
      ▼
  Groq API (Llama 3.3 70B) ──► respuesta
      │
      ▼
   api.py (FastAPI · POST /consultar_manual)
      │
      ▼  HTTP request
cliente_rag.py (chat en terminal)
```

### Estructura del proyecto

```
proyecto-rag-gp200/
├── .env                   # tu GROQ_API_KEY (nunca se sube a git)
├── .gitignore
├── requirements.txt
├── manual_gp200.pdf       # el manual (agrégalo tú, no viene incluido)
├── ingest.py              # Paso 1: indexa el PDF en ChromaDB
├── app.py                 # Paso 2: lógica RAG (retrieval + generación)
├── api.py                 # Paso 3: expone la lógica RAG como API (FastAPI)
├── cliente_rag.py         # Paso 4: chat en terminal, consume la API
└── chroma_db/             # se genera automáticamente al correr ingest.py
```

### Stack técnico

| Componente | Tecnología |
|---|---|
| API | FastAPI + Uvicorn |
| Orquestación | LangChain (`langchain-community`, `langchain-core`) |
| Embeddings | HuggingFace `paraphrase-multilingual-MiniLM-L12-v2` (local, gratis, corre en tu CPU) |
| Base de datos vectorial | ChromaDB (persistente, local) |
| LLM de generación | Groq — `llama-3.3-70b-versatile` |
| Carga de PDF | `PyPDFLoader` |
| Chunking | `RecursiveCharacterTextSplitter` |
| Cliente | `requests` (CLI en terminal) |

### Requisitos previos

- Python 3.11 o superior
- Una cuenta gratuita de Groq para obtener tu API key: **[console.groq.com/keys](https://console.groq.com/keys)**
- El manual del GP-200 en PDF, guardado como `manual_gp200.pdf` en la raíz del proyecto

### Instalación

```bash
# 1. Crear y activar entorno virtual
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Instalar dependencias
pip install -r requirements.txt
```

### Configurar variables de entorno

Crea un archivo `.env` en la raíz del proyecto:

```
GROQ_API_KEY=tu_clave_aqui
```

### Cómo usarlo

⚠️ **Importante:** `cliente_rag.py` habla por HTTP con `api.py`, así que primero hay que levantar el servicio de la API y dejarlo corriendo antes de usar el cliente.

```bash
# Paso 1: indexar el manual (solo la primera vez, o si cambias el PDF)
python ingest.py

# Paso 2: levantar la API (déjala corriendo en esta terminal)
python api.py

# Paso 3: en OTRA terminal (con el venv activado), correr el cliente de chat
python cliente_rag.py
```

La primera vez que corras `ingest.py`, HuggingFace descargará el modelo de embeddings (~470 MB) — es un proceso único, no vuelve a pasar en las siguientes corridas.

Mientras `api.py` esté corriendo, también puedes probar el endpoint directamente desde el navegador en `http://127.0.0.1:8000/docs` (documentación interactiva de FastAPI).

### Ejemplo de uso

```
Ingrese una pregunta sobre el manual del Valeton GP-200 ('salir' o 'exit' para terminar): ¿Cómo configuro el pedal de expresión?

Respuesta del RAG:
Para configurar el pedal de expresión: [...]
```

---

## 🇬🇧 English

### What this project does

The system reads the GP-200 manual PDF, splits it into chunks, generates vector embeddings for each chunk, and stores them in a local vector database (ChromaDB). That search-and-generate logic is exposed as a REST API with FastAPI. When you ask a question from the terminal client, it sends an HTTP request to the API, which retrieves the most relevant chunks from the manual and passes them to a language model (Llama 3.3 70B via Groq), which generates an answer grounded only in that real context — not in whatever the model "assumes" about effects pedals in general.

### Architecture

```
manual_gp200.pdf
      │
      ▼
 ingest.py  ──►  chunking (800 chars, 150 overlap)
      │              │
      │              ▼
      │      local embeddings (HuggingFace, multilingual)
      │              │
      │              ▼
      └────────►  ChromaDB (./chroma_db)
                       │
                       ▼  (similarity_search, k=n_resultados)
     app.py  ◄─────────┘
      │
      ▼
  Groq API (Llama 3.3 70B) ──► answer
      │
      ▼
   api.py (FastAPI · POST /consultar_manual)
      │
      ▼  HTTP request
cliente_rag.py (terminal chat)
```

### Project structure

```
proyecto-rag-gp200/
├── .env                   # your GROQ_API_KEY (never committed to git)
├── .gitignore
├── requirements.txt
├── manual_gp200.pdf       # the manual (add it yourself, not included)
├── ingest.py              # Step 1: indexes the PDF into ChromaDB
├── app.py                 # Step 2: RAG logic (retrieval + generation)
├── api.py                 # Step 3: exposes the RAG logic as an API (FastAPI)
├── cliente_rag.py         # Step 4: terminal chat, consumes the API
└── chroma_db/             # auto-generated when you run ingest.py
```

### Tech stack

| Component | Technology |
|---|---|
| API | FastAPI + Uvicorn |
| Orchestration | LangChain (`langchain-community`, `langchain-core`) |
| Embeddings | HuggingFace `paraphrase-multilingual-MiniLM-L12-v2` (local, free, runs on your CPU) |
| Vector database | ChromaDB (persistent, local) |
| Generation LLM | Groq — `llama-3.3-70b-versatile` |
| PDF loading | `PyPDFLoader` |
| Chunking | `RecursiveCharacterTextSplitter` |
| Client | `requests` (terminal CLI) |

### Prerequisites

- Python 3.11 or higher
- A free Groq account to get your API key: **[console.groq.com/keys](https://console.groq.com/keys)**
- The GP-200 manual as a PDF, saved as `manual_gp200.pdf` in the project root

### Installation

```bash
# 1. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

### Setting environment variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_key_here
```

### Usage

⚠️ **Important:** `cliente_rag.py` talks to `api.py` over HTTP, so you need to start the API service first and leave it running before using the client.

```bash
# Step 1: index the manual (only the first time, or if the PDF changes)
python ingest.py

# Step 2: start the API (leave it running in this terminal)
python api.py

# Step 3: in ANOTHER terminal (with the venv activated), run the chat client
python cliente_rag.py
```

The first time you run `ingest.py`, HuggingFace will download the embeddings model (~470 MB) — this only happens once.

While `api.py` is running, you can also try the endpoint directly from your browser at `http://127.0.0.1:8000/docs` (FastAPI's interactive docs).

### Example

```
Ingrese una pregunta sobre el manual del Valeton GP-200 ('salir' o 'exit' para terminar): How do I configure the expression pedal?

Respuesta del RAG:
To configure the expression pedal: [...]
```

---

<p align="center"><i>Built by Edgar Méndez · RAG learning project · 2026</i></p>
