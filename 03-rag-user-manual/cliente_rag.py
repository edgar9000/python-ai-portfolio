from app import consultar_manual 

def main(): 
    print("=" * 60) 
    print("■ ASISTENTE VIRTUAL VALETON GP-200 (RAG Local + Groq)") 
    print("Escribe 'salir' para terminar la consulta.") 
    print("=" * 60 + "\n") 
    while True: 
        pregunta = input("\nTu pregunta sobre el GP-200: ") 
        if pregunta.lower() in ["salir", "exit"]:
            print("¡Hasta luego!") 
            break 
        if not pregunta.strip(): 
            print("Por favor, ingresa una pregunta válida.")
            continue 
        print("■ Buscando en el manual...")
        try: 
            respuesta = consultar_manual(pregunta) 
            print(f"\n■ Respuesta:\n{respuesta}") 
        except Exception as e: 
            print(f"■ Error: {e}") 

if __name__ == "__main__": 
    main()