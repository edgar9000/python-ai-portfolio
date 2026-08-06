from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn
from app import consultar_manual

app = FastAPI(
    title="API de Consulta del Manual del Valeton GP-200",
    description="Esta API permite consultar el manual del Valeton GP-200 utilizando un modelo RAG con Groq.")

# Habilitar CORS para permitir llamadas desde el navegador (React, Next.js, etc.)
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)

# Validadores de Pydantic
class PreguntaRAG(BaseModel):
    pregunta: str = Field(
        ..., 
        min_length=3,
        max_length=500,
        example="¿Cómo configuro el pedal de expresión?"
    )
    n_resultados: int = Field(
        default=5, 
        example=5,
        description="Número de fragmentos relevantes a recuperar del manual." 
    )

class RespuestaRAG(BaseModel):
    respuesta: str = Field(
        ..., 
        example="Para configurar el pedal de expresión, primero debes..."
    )

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    return {"status": "API de Consulta del Manual del Valeton GP-200 está funcionando correctamente."}

@app.post("/consultar_manual", response_model=RespuestaRAG, status_code=status.HTTP_200_OK)
async def consultar_manual_endpoint(body: PreguntaRAG) -> str:
    """
    Endpoint para consultar el manual del Valeton GP-200 utilizando RAG con Groq.
    
    - **pregunta**: La pregunta que deseas hacer sobre el manual.
    - **n_resultados**: Número de fragmentos relevantes a recuperar del manual (opcional, por defecto 5).
    
    Retorna la respuesta generada por el modelo basada en los fragmentos recuperados.
    """
    try:
        respuesta = consultar_manual(body.pregunta, body.n_resultados)
        return {"respuesta": respuesta}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar la consulta: {e}")

if __name__ == "__main__":
    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)