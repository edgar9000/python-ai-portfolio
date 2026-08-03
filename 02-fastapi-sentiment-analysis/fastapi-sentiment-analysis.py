from fastapi import FastAPI
from httpx import request
from pydantic import BaseModel
from transformers import pipeline
import uvicorn

app = FastAPI(title="Sentiment Analysis API", description="An API for sentiment analysis using Hugging Face Transformers", version="1.0.0")

sentiment_model = pipeline("sentiment-analysis"
                           ,model="pysentimiento/robertuito-sentiment-analysis")

class AnalyzeRequest(BaseModel):
    text: str

@app.post("/analyze")
def analyze_text(request: AnalyzeRequest):
    # El modelo devuelve una lista de diccionarios
    result = sentiment_model(request.text)[0]

    return {
    "text_analyzed": request.text,
    "sentiment": result["label"],
    "confidence": round(result["score"], 4)
}

if __name__ == "__main__":
    uvicorn.run("fastapi-sentiment-analysis:app", host="127.0.0.1", port=8000, reload=True)
    '''texto = "Me encanta este producto, es realmente útil y de buena calidad."
    resultado = analyze_text(AnalyzeRequest(text=texto))
    print(resultado)'''
    