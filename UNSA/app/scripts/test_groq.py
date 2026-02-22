
import os
import requests
from dotenv import load_dotenv

load_dotenv('.env.local')

api_key = os.getenv('GROQ_API_KEY')
base_url = os.getenv('GROQ_BASE_URL', 'https://api.groq.com/openai/v1')
model = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')

def test_groq():
    print(f"--- Probando Groq API ---")
    print(f"Modelo: {model}")
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": model,
        "messages": [{"role": "user", "content": "Hola, responde con 'OK' si recibes esto."}],
        "max_tokens": 10
    }
    
    try:
        response = requests.post(f"{base_url}/chat/completions", headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            print(f"Respuesta: {result['choices'][0]['message']['content']}")
            print("¡API Key funcional!")
        else:
            print(f"Error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Falla de conexión: {str(e)}")

if __name__ == "__main__":
    test_groq()
