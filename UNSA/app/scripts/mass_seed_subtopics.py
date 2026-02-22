
import os
import time
from supabase import create_client, Client
from groq import Groq
from dotenv import load_dotenv

load_dotenv('.env.local')

# Supabase Setup
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

# Groq Setup
import os
import requests
import json

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

def generate_subtopic_content(subject_name, topic_name, subtopic_name):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    prompt = f"Actúa como un profesor experto de la Universidad Nacional de San Agustín (UNSA). Proporciona información detallada y estructurada para el subtema '{subtopic_name}' dentro del tema '{topic_name}' de la materia {subject_name}. Estilo Markdown, académico, con 'Dato UNSA'."
    
    payload = {
        "messages": [{"role": "user", "content": prompt}],
        "model": "llama-3.1-8b-instant"
    }
    
    max_retries = 3
    base_delay = 3
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=payload)
            if response.status_code == 429:
                wait = base_delay * (2 ** attempt)
                print(f" (Rate limit! Esperando {wait}s...)", end="", flush=True)
                time.sleep(wait)
                continue
            
            response.raise_for_status()
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            if attempt == max_retries - 1:
                print(f"Error generando para {subtopic_name}: {e}")
                return None
            time.sleep(base_delay)
    return None

def main():
    # LISTA DE LETRAS PRIORIZADA POR EL USUARIO
    TARGET_SUBJECTS = ['BIO', 'FIL', 'CIV', 'GEO', 'LEN', 'HIS', 'PSI', 'RL', 'RV', 'LIT']
    
    print(f"--- 🚀 Iniciando Población Masiva (Fase: LETRAS) ---")
    print(f"Materias objetivo: {', '.join(TARGET_SUBJECTS)}")
    
    # Obtener IDs de las materias objetivo
    sub_res = supabase.table("subjects").select("id, code").in_("code", TARGET_SUBJECTS).execute()
    subject_map = {s['id']: s['code'] for s in sub_res.data}
    target_ids = list(subject_map.keys())

    # 1. Obtener subtemas sin contenido que pertenezcan a las materias objetivo
    # Primero obtenemos los topics de esas materias
    topic_res = supabase.table("topics").select("id, name, subject_id, week_number").in_("subject_id", target_ids).execute()
    topic_dict = {t['id']: t for t in topic_res.data}
    topic_ids = list(topic_dict.keys())

    # Ahora los subtopics sin contenido
    subres = supabase.table("subtopics").select("id, name, topic_id").is_("content", "null").in_("topic_id", topic_ids).order("topic_id").execute()
    
    if not subres.data:
        print("🎉 ¡Todos los subtemas de Letras tienen contenido!")
        return

    print(f"Encontrados {len(subres.data)} subtemas pendientes en el bloque Letras.")

    # Obtener nombres de materias para el prompt
    subjects_full = supabase.table("subjects").select("id, name").in_("id", target_ids).execute()
    subject_names = {s['id']: s['name'] for s in subjects_full.data}

    for st in subres.data:
        st_id = st['id']
        st_name = st['name']
        topic_id = st['topic_id']
        
        topic_info = topic_dict[topic_id]
        topic_name = topic_info['name']
        subject_id = topic_info['subject_id']
        week = topic_info['week_number']
        subject_name = subject_names[subject_id]
        
        print(f"\n[{subject_name} S{week}] {topic_name} -> {st_name}")
        print(f"  - Investigando...", end="", flush=True)
        
        content = generate_subtopic_content(subject_name, topic_name, st_name)
        
        if content:
            supabase.table("subtopics").update({"content": content}).eq("id", st_id).execute()
            print(" ✅")
        else:
            print(" ❌")
        
        # Rate limit prevention (Groq free tier is approx 30 RPM or less depending on model)
        time.sleep(2)

if __name__ == "__main__":
    main()
