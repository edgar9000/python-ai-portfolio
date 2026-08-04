import os
from dotenv import load_dotenv 
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_community.vectorstores import Chroma

load_dotenv()  # Carga variables de entorno desde un archivo .env

BASEDIR = os.path.dirname(os.path.abspath(__file__))  # Directorio base del script
PDF_PATH = os.path.join(BASEDIR, "manual_gp200.pdf")  # Ruta al archivo PDF
CHROMA_PATH = os.path.join(BASEDIR,"./chroma_db")

def indexar_manual():
    if not os.path.exists(PDF_PATH):
        raise FileNotFoundError(f"No se encontró el archivo PDF en la ruta: {PDF_PATH}")   

print("■ Cargando documento PDF...")
loader = PyPDFLoader(PDF_PATH)
documentos = loader.load()

print("✂■ Aplicando Chunking inteligente...")
splitter = RecursiveCharacterTextSplitter( chunk_size=800, chunk_overlap=150,separators=["\n\n", "\n", " ", ""] )

chunks = splitter.split_documents(documentos)
print(f"■ Creados{len(chunks)} fragmentos.") 

print("■ Generando Embeddings locales (all-MiniLM-L6-v2)...")
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2") 

print("■Guardando en base de datos vectorial ChromaDB...")
vectorstore = Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory=CHROMA_PATH )
print("■ ¡Indexación completada con éxito!") 

if __name__ == "__main__": 
    indexar_manual()

    