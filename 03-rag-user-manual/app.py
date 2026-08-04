import os 
from dotenv import load_dotenv 
from langchain_huggingface import HuggingFaceEmbeddings 
from langchain_community.vectorstores import Chroma 
from langchain_groq import ChatGroq 
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()  # Carga variables de entorno desde un archivo .env

BASEDIR = os.path.dirname(os.path.abspath(__file__))  # Directorio base del script
PDF_PATH = os.path.join(BASEDIR, "manual_gp200.pdf")  # Ruta al archivo PDF
CHROMA_PATH = os.path.join(BASEDIR,"./chroma_db")

def consultar_manual(pregunta: str):
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    vectorstore = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings) 

    # RETRIEVAL MANUAL: Busca los 3 fragmentos más parecidos en ChromaDB
    docs = vectorstore.similarity_search(pregunta, k=5)

    if not docs:
        return "No se encontraron fragmentos relevantes en la base de datos."

    # Unimos el texto plano de los 3 fragmentos recuperados
    contexto = "\n\n---\n\n".join([doc.page_content for doc in docs])

    # Configurar el LLM con Groq
    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile",
        temperature=0.1,
        api_key=os.getenv("GROQ_API_KEY")
    )
    
    #Construir las instrucciones del sistema con el contexto inyectado
    system_prompt = (
        "Eres un asistente técnico experto en el procesador de efectos Valeton GP-200.\n"
        "Responde a la pregunta del usuario detallando los PASOS E INSTRUCCIONES EXACTAS en español "
        "basándote ÚNICAMENTE en el siguiente contexto extraído del manual:\n\n"
        f"{contexto}\n\n"
        "REGLA CRÍTICA: No le digas al usuario que 'consulte la sección X' ni le mandes a leer el manual. "
        "Extrae y explica tú mismo el procedimiento paso a paso. "
        "Si los pasos exactos no están en el contexto, responde: "
        "'No encontré los pasos específicos en el manual del Valeton GP-200.'"
    )

    #GENERACIÓN: Enviar el prompt directamente a Groq
    mensajes = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=pregunta)
    ]

    respuesta = llm.invoke(mensajes)
    return respuesta.content
    
"""
if __name__ == "__main__": 
    pregunta = "¿Cómo configuro el pedal de expresión?" 
    print(f"Pregunta: {pregunta}\n") 
    print("Respuesta del RAG:\n", consultar_manual(pregunta))
"""