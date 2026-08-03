Markdown
# 🤖 Groq API CLI Chatbot with Memory

An interactive Python CLI chatbot that leverages **Groq's** high-speed inference engine to run modern open-weights LLMs with real-time response speeds while maintaining session-based conversational memory.

---

## 🚀 Key Features

* **Ultra-Fast Inference:** Powered by Groq's LPU (Language Processing Unit) infrastructure.
* **Conversational Memory:** Retains full dialogue context across multi-turn interactions during the active CLI session.
* **Secure Credential Handling:** Loads environment variables securely using `python-dotenv` to keep API keys out of version control.

---

## 🛠️ Prerequisites

* **Python 3.10+** installed on your system.
* An active **Groq Cloud** account and API key. Get one at [Groq Cloud Console](https://console.groq.com/).

---

## 📦 Installation & Setup

### 1. Clone the repository & navigate to the project directory
```bash
git clone [https://github.com/tu-usuario/python-ai-portfolio.git](https://github.com/tu-usuario/python-ai-portfolio.git)
cd python-ai-portfolio/01-groq-chatbot-memoria
2. Install dependencies
Install the required Python packages using pip:

Bash
pip install groq python-dotenv
3. Environment Variable Configuration (.env)
To authenticate with the Groq API:

Create a .env file inside the 01-groq-chatbot-memoria folder (or copy .env.example).

Add your Groq API key:

Fragmento de código
GROQ_API_KEY=your_groq_api_key_here
⚠️ Security Notice: The .env file contains sensitive credentials and is ignored by Git via .gitignore. Never commit your actual API keys to a public repository.

🏃‍♂️ Usage
Run the main script from your terminal:

Bash
python "Chatbot CLI con Memoria (Groq API).py"
Type your prompt and press Enter. To exit the chat session, type salir.