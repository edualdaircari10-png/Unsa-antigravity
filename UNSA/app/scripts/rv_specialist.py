
import os
import re
from pypdf import PdfReader
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

PDF_PATH = "c:/Users/edu/UNSA/BANCO DE CONTENIDO DIGITAL - RAZONAMIENTO VERBAL.pdf"

def extract_roots():
    print("--- Extrayendo Raíces y Prefijos ---")
    reader = PdfReader(PDF_PATH)
    # Las raíces están entre las páginas 45 y 52 aprox
    all_roots = []
    
    # Rango de páginas con raíces (en base a OCR previo)
    for page_num in range(44, 52): 
        text = reader.pages[page_num].extract_text()
        # Buscar patrones "Raiz: significado" o "Palabra, palabra: significado"
        # Ejemplo: "A, an, am: privación o negación"
        matches = re.finditer(r"([A-Z][a-z]+(?:, [a-z]+)*):\s*([^.\n]+)", text)
        for m in matches:
            root = m.group(1).split(',')[0].strip()
            meaning = m.group(2).strip()
            origin = 'Griega' if page_num < 47 else 'Latina'
            all_roots.append({"root": root, "meaning": meaning, "origin": origin, "examples": []})

    if all_roots:
        # Eliminar duplicados en la misma lista antes de upsert
        unique_roots = {r['root']: r for r in all_roots}.values()
        supabase.table("rv_roots").upsert(list(unique_roots), on_conflict="root").execute()
        print(f"Raíces cargadas: {len(unique_roots)}")

def extract_vocabulary():
    print("--- Extrayendo Vocabulario Avanzado ---")
    reader = PdfReader(PDF_PATH)
    words_data = []
    
    # Buscar palabras en EJERCICIOS DE APLICACIÓN y pasajes teóricos
    for page in reader.pages:
        text = page.extract_text()
        # Buscar palabras en mayúsculas que podrían ser términos clave
        # Ejemplo: "TEMA 3 SINONIMIA CONTEXTUAL DENOTATIVA"
        # O palabras resaltadas en ejercicios "5. BONHOMÍA"
        matches = re.finditer(r"(\d+)\.\s+([A-ZÁÉÍÓÚ\s]{4,15})\b", text)
        for m in matches:
            word = m.group(2).strip().capitalize()
            if len(word) > 3 and word.upper() not in ["SOLUCIÓN", "TEMA", "FASE", "UNSA"]:
                words_data.append({
                    "word": word,
                    "definition": "Término oficial del Banco de Contenido UNSA.",
                    "example": "Consulte la sección de ejercicios para ver el uso contextual."
                })
    
    # Upsert con un subconjunto único
    unique_words = {w['word']: w for w in words_data}.values()
    if unique_words:
        supabase.table("rv_vocabulary").upsert(list(unique_words), on_conflict="word").execute()
        print(f"Vocabulario cargado: {len(unique_words)} palabras")

def extract_reading_texts():
    print("--- Extrayendo Textos de Comprensión ---")
    reader = PdfReader(PDF_PATH)
    texts = []
    
    # Los textos suelen empezar con "TEXTO 1", "TEXTO 2", etc.
    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + "\n"
        
    # Splitear por "TEXTO [Número]"
    sections = re.split(r"TEXTO\s+\d+", full_text)
    for i, content in enumerate(sections[1:]): # Saltar el pre-primer texto
        if len(content) < 200: continue
        
        # Limpiar un poco el contenido
        clean_content = content.replace("EJERCICIOS PROPUESTOS", "").strip()
        title = f"Lectura de Práctica {i+1}"
        
        # Intentar encontrar un título real si dice "TÍTULO: ..."
        title_match = re.search(r"TÍTULO:\s*([^\n]+)", content)
        if title_match:
            title = title_match.group(1).strip()
            
        texts.append({
            "title": title,
            "text_content": clean_content[:2000], # Cap a reasonable size
            "level": "Pre-U",
            "questions": []
        })

    if texts:
        supabase.table("rv_reading_texts").upsert(texts).execute()
        print(f"Textos cargados: {len(texts)}")

if __name__ == "__main__":
    extract_roots()
    extract_vocabulary()
    extract_reading_texts()
