
import os
from pypdf import PdfReader
import re

def extract_syllabus():
    syllabus = {}
    for i in range(1, 11):
        file_path = f"c:/Users/edu/UNSA/Semana {i:02d} Palabras clave.pdf"
        if not os.path.exists(file_path):
            continue
        
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        
        # Encontrar la sección de FILOSOFÍA
        # El formato parece ser: MATERIA \n Temas
        match = re.search(r"FILOSOFÍA\s+(.*?)(?=\n[A-Z\s]+|$)", text, re.S | re.I)
        if match:
            topics_text = match.group(1).strip()
            # Limpiar ruidos y splitear por "-" o similares
            clean_topics = [t.strip() for t in re.split(r'[-–•]', topics_text) if t.strip()]
            syllabus[i] = clean_topics
    
    for week, topics in syllabus.items():
        print(f"Semana {week}: {topics}")

if __name__ == "__main__":
    extract_syllabus()
