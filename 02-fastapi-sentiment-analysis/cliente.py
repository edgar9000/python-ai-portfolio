import requests

# URL donde está escuchando tu FastAPI
URL = "http://127.0.0.1:8000/analyze"

while True:
    input_text = input("Ingrese un texto para analizar ('salir' o 'exit' para terminar): ")
    if input_text.lower() in ("salir", "exit"):
        print("Saliendo del programa.")
        break
    try:
        response = requests.post(URL, json={"text": input_text})
        if response.status_code == 200:
            result = response.json()
            print(f"Text analizado: {result['text_analyzed']}")
            print(f"Sentimiento: {result['sentiment']}")
            print(f"Confianza: {result['confidence']}")
        else:
            print(f"  ❌ Error en la solicitud: {response.status_code} - {response.text}\n") 
    except Exception as e:
        print(f"  ❌ No se pudo conectar con el servidor: {e}\n")
