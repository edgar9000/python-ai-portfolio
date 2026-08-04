# 🎸 Valeton GP-200 RAG Assistant

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-vector--store-orange)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama%203.3%2070B-F55036)

Un asistente conversacional que responde preguntas sobre el manual del procesador de efectos **Valeton GP-200**, usando una arquitectura RAG (Retrieval-Augmented Generation) 100% local en la parte de embeddings, con generación de respuestas vía la API de Groq.

**Language / Idioma:** [🇪🇸 Español](#-español) · [🇬🇧 English](#-english)

---

## 🇪🇸 Español

### Qué hace este proyecto

El sistema lee el manual del GP-200 en PDF, lo divide en fragmentos, genera representaciones vectoriales (embeddings) de cada fragmento y las guarda en una base de datos vectorial local (ChromaDB). Cuando haces una pregunta, el sistema busca los fragmentos más relevantes del manual y se los pasa a un modelo de lenguaje (Llama 3.3 70B vía Groq) para que genere una respuesta basada únicamente en ese contexto real — no en lo que el modelo "cree" saber sobre pedales de efectos en general.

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
                       ▼  (similarity_search, k=5)
     app.py  ◄─────────┘
      │
      ▼
  Groq API (Llama 3.3 70B) ──► respuesta final
      │
      ▼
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
├── cliente_rag.py         # Paso 3: chat interactivo en terminal
└── chroma_db/             # se genera automáticamente al correr ingest.py
```

### Stack técnico

| Componente | Tecnología |
|---|---|
| Orquestación | LangChain (`langchain-community`, `langchain-core`) |
| Embeddings | HuggingFace `paraphrase-multilingual-MiniLM-L12-v2` (local, gratis, corre en tu CPU) |
| Base de datos vectorial | ChromaDB (persistente, local) |
| LLM de generación | Groq — `llama-3.3-70b-versatile` |
| Carga de PDF | `PyPDFLoader` |
| Chunking | `RecursiveCharacterTextSplitter` |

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

```bash
# Paso 1: indexar el manual (solo la primera vez, o si cambias el PDF)
python ingest.py

# Paso 2: chatear con el manual
python cliente_rag.py
```

La primera vez que corras `ingest.py`, HuggingFace descargará el modelo de embeddings (~470 MB) — es un proceso único, no vuelve a pasar en las siguientes corridas.

### Ejemplo de uso

```
■ ASISTENTE VIRTUAL VALETON GP-200 (RAG Local + Groq)
Escribe 'salir' para terminar la consulta.

Tu pregunta sobre el GP-200: ¿Cómo configuro el pedal de expresión?
■ Buscando en el manual...

■ Respuesta:
Para configurar el pedal de expresión: [...]
```

### ⚠️ Nota técnica sobre `ingest.py`

Tal como está el archivo, el cuerpo de `indexar_manual()` solo contiene la validación de que el PDF exista — el resto de la lógica (cargar el PDF, hacer chunking, generar embeddings y guardarlos) está sin indentar, por lo que en realidad se ejecuta a nivel de módulo apenas se importa el archivo, no cuando llamas a la función. Hoy "funciona" porque ejecutas el script directamente, pero si algún día importas `indexar_manual` desde otro archivo (como haces con `consultar_manual` en `app.py`), no se comportará como esperas. Fix sugerido:

```python
def indexar_manual():
    if not os.path.exists(PDF_PATH):
        raise FileNotFoundError(f"No se encontró el archivo PDF en la ruta: {PDF_PATH}")

    print("Cargando documento PDF...")
    loader = PyPDFLoader(PDF_PATH)
    documentos = loader.load()

    print("Aplicando chunking...")
    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=150, separators=["\n\n", "\n", " ", ""])
    chunks = splitter.split_documents(documentos)
    print(f"Creados {len(chunks)} fragmentos.")

    print("Generando embeddings locales...")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

    print("Guardando en ChromaDB...")
    Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory=CHROMA_PATH)
    print("¡Indexación completada con éxito!")
```
(todo el bloque queda indentado dentro de la función)

### Próximos pasos posibles

- Exponer `consultar_manual()` como endpoint con FastAPI en vez de solo CLI
- Agregar de qué página del manual viene cada respuesta (citas de fuente)
- Dockerizar el proyecto y agregar tests con `pytest`

---

## 🇬🇧 English

### What this project does

The system reads the GP-200 manual PDF, splits it into chunks, generates vector embeddings for each chunk, and stores them in a local vector database (ChromaDB). When you ask a question, the system retrieves the most relevant chunks from the manual and passes them to a language model (Llama 3.3 70B via Groq), which generates an answer grounded only in that real context — not in whatever the model "assumes" about effects pedals in general.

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
                       ▼  (similarity_search, k=5)
     app.py  ◄─────────┘
      │
      ▼
  Groq API (Llama 3.3 70B) ──► final answer
      │
      ▼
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
├── cliente_rag.py         # Step 3: interactive terminal chat
└── chroma_db/             # auto-generated when you run ingest.py
```

### Tech stack

| Component | Technology |
|---|---|
| Orchestration | LangChain (`langchain-community`, `langchain-core`) |
| Embeddings | HuggingFace `paraphrase-multilingual-MiniLM-L12-v2` (local, free, runs on your CPU) |
| Vector database | ChromaDB (persistent, local) |
| Generation LLM | Groq — `llama-3.3-70b-versatile` |
| PDF loading | `PyPDFLoader` |
| Chunking | `RecursiveCharacterTextSplitter` |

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

```bash
# Step 1: index the manual (only the first time, or if the PDF changes)
python ingest.py

# Step 2: chat with the manual
python cliente_rag.py
```

The first time you run `ingest.py`, HuggingFace will download the embeddings model (~470 MB) — this only happens once.

### Example

```
■ VALETON GP-200 VIRTUAL ASSISTANT (Local RAG + Groq)
Type 'salir' to exit.

Your question about the GP-200: How do I configure the expression pedal?
■ Searching the manual...

■ Answer:
To configure the expression pedal: [...]
```

### ⚠️ Technical note on `ingest.py`

As currently written, the body of `indexar_manual()` only contains the file-existence check — the rest of the logic (loading the PDF, chunking, generating embeddings, saving to Chroma) is unindented, so it actually runs at module level as soon as the file is imported, rather than when the function is called. It "works" today because you run the script directly, but if you ever import `indexar_manual` from another file (the way `app.py` imports `consultar_manual`), it won't behave as expected. Suggested fix: indent that whole block inside the function (see the corrected version in the Spanish section above — same fix applies).

### Possible next steps

- Expose `consultar_manual()` as a FastAPI endpoint instead of CLI-only
- Add source citations (which manual page each answer came from)
- Dockerize the project and add `pytest` tests

---

<p align="center"><i>Built by Edgar Méndez · RAG learning project · 2026</i></p>
