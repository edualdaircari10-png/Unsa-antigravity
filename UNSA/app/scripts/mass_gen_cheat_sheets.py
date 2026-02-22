
import os
import time
import requests
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')

# Setup
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
service_key: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or key
supabase: Client = create_client(url, service_key)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

TARGET_SUBJECTS = ['QUI', 'MAT', 'RM', 'FIS', 'RL']

def generate_cheat_sheet(subject_name, subject_code):
    api_url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Prompt específico según la materia
    prompts = {
        'QUI': "Actúa como profesor experto de Química de la UNSA. Genera un FORMULARIO DE MEMORIZACIÓN CRÍTICA. Incluye: Tabla periódica (datos clave), gases nobles, configuración electrónica (regla del serrucho y excepciones), tipos de enlaces, nomenclatura y estequiometría. Formato Markdown con tablas y negritas.",
        'MAT': "Actúa como profesor experto de Matemática (Álgebra, Aritmética, Geometría, Trigonometría) de la UNSA. Genera un FORMULARIO DE MEMORIZACIÓN CRÍTICA. Incluye: Productos notables, logaritmos, matrices, áreas y volúmenes, identidades trigonométricas fundamentales y reglas de divisibilidad. Formato Markdown.",
        'RM': "Actúa como profesor experto de Razonamiento Matemático de la UNSA. Genera un FORMULARIO DE MEMORIZACIÓN CRÍTICA. Incluye: Sucesiones, series, cronometría, fracciones, probabilidades y métodos prácticos (rombo, cangrejo, etc.). Formato Markdown.",
        'FIS': "Actúa como profesor experto de Física de la UNSA. Genera un FORMULARIO DE MEMORIZACIÓN CRÍTICA. Incluye: Fórmulas de Cinemática (MRU/MRUV), Dinámica, Trabajo/Energía, Fluidos (Arquímedes), Calorimetría y Electrodinámica (Ohm/Kirchhoff). Formato Markdown.",
        'RL': "Actúa como profesor experto de Razonamiento Lógico de la UNSA. Genera un FORMULARIO DE MEMORIZACIÓN CRÍTICA. Incluye: Tablas de verdad, equivalencias lógicas, leyes de De Morgan, silogismos y lógica de clases. Formato Markdown."
    }
    
    prompt = prompts.get(subject_code, f"Genera un formulario de lo más importante a memorizar para la materia {subject_name} enfocado en el examen UNSA. Formato Markdown.")
    
    payload = {
        "messages": [
            {"role": "system", "content": "Eres un tutor experto en preparación pre-universitaria para la UNSA. Tu objetivo es crear formularios de memorización de alto impacto."},
            {"role": "user", "content": prompt}
        ],
        "model": "llama-3.1-8b-instant" # Usamos el rápido para esto también
    }
    
    try:
        response = requests.post(api_url, headers=headers, json=payload)
        response.raise_for_status()
        return response.json()['choices'][0]['message']['content']
    except Exception as e:
        print(f"Error generando para {subject_code}: {e}")
        return None

def main():
    print("--- 📝 Iniciando Generación de Formularios de Memorización ---")
    
    res = supabase.table("subjects").select("id, name, code").in_("code", TARGET_SUBJECTS).execute()
    
    for s in res.data:
        s_id = s['id']
        s_name = s['name']
        s_code = s['code']
        
        print(f"\nProcesando {s_name} ({s_code})...", end="", flush=True)
        
        content = generate_cheat_sheet(s_name, s_code)
        
        if content:
            supabase.table("subjects").update({"cheat_sheet": content}).eq("id", s_id).execute()
            print(" ✅ Guardado.")
        else:
            print(" ❌ Falló.")
        
        time.sleep(2)

if __name__ == "__main__":
    main()
