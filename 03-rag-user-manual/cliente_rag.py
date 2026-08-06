import requests

# URL donde está escuchando tu FastAPI
URL = "http://127.0.0.1:8000/consultar_manual"

while True:
    input_text = input("Ingrese una pregunta sobre el manual del Valeton GP-200 ('salir' o 'exit' para terminar): ")
    if input_text.lower() in ("salir", "exit"):
        print("Saliendo del programa.")
        break
    try:
        response = requests.post(URL, json={"pregunta": input_text, "n_resultados": 5})
        if response.status_code == 200:
            result = response.json()
            print(f"\nRespuesta del RAG:\n{result['respuesta']}\n")
        else:
            print(f"  ❌ Error en la solicitud: {response.status_code} - {response.text}\n") 
    except Exception as e:
        print(f"  ❌ No se pudo conectar con el servidor: {e}\n")