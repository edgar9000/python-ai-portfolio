import os
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv


# Carga variables de entorno (tu archivo .env debe tener GROQ_API_KEY)
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")


# Validación explícita antes de llamar al cliente
if not api_key:
    raise ValueError(f"No se encontró la GROQ_API_KEY en la ruta: {env_path}")

# Apuntamos el cliente de OpenAI hacia los servidores de Groq
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=api_key
)
# client = OpenAI(api_key=api_key)


def chat_client():
    print("🤖 AI Chat iniciado. Escribe 'salir' para terminar.")
    messages = [{"role": "system", "content": "Eres un asistente de chat con memoria."}]

    while True:
        user_input = input("Tú: ")
        messages.append({"role": "user", "content": user_input})

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            temperature=0.7,
        )

        ai_response = response.choices[0].message.content
        messages.append({"role": "assistant", "content": ai_response})
        print(f"AI: {ai_response}")


if __name__ == "__main__":
    chat_client()
