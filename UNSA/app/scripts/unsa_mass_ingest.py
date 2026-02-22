
import os
import re
from pypdf import PdfReader
from supabase import create_client, Client
from dotenv import load_dotenv

# Configuración
load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

PDF_DIR = "c:/Users/edu/UNSA"

SUBJECT_MAP = {
    'BIOLOGIA': 'BIO',
    'CIVICA': 'CIV',
    'FILOSOFIA': 'FIL',
    'FISICA': 'FIS',
    'GEOGRAFIA': 'GEO',
    'HISTORIA': 'HIS',
    'INGLES': 'ING',
    'LENGUAJE': 'LEN',
    'LITERATURA': 'LIT',
    'MATEMATICA': 'MAT',
    'PSICOLOGIA': 'PSI',
    'QUIMICA': 'QUI',
    'RAZ LOGICO': 'RL',
    'RAZONAMIENTO LOGICO': 'RL',
    'RAZ MATEMATICO': 'RM',
    'RAZONAMIENTO MATEMATICO': 'RM',
    'RAZ VERBAL': 'RV',
    'RAZONAMIENTO VERBAL': 'RV'
}

def extract_topics_from_pdf(file_path, week_num):
    try:
        reader = PdfReader(file_path)
        text = ""
        # Solo necesitamos las primeras páginas para el título
        for i in range(min(2, len(reader.pages))):
            text += reader.pages[i].extract_text()
        
        lines = text.split('\n')
        topic_candidates = []
        
        # Saltarse las líneas de encabezado comunes
        skip_keywords = ["SOLUCIONARIO", "II FASE", "CEPRUNSA", "INGENIERIAS", "BIOMEDICAS", "SOCIALES", "FILOSOFIA", "BIOLOGIA", "MATEMATICA", "RAZONAMIENTO", "INGENIERÍAS", "BIOMÉDICAS"]
        
        # Ignorar las primeras líneas de cada página (suelen ser encabezados)
        for line in lines[8:25]: 
            line = line.strip()
            if not line or len(line) < 5: continue
            
            # Si la línea es puramente un número de página o un área, saltar
            if line.isdigit(): continue
            if any(k in line.upper() for k in ["INGENIER", "BIOMÉD", "SOCIAL", "SOLUCIONARIO"]): continue
            if any(k == line.upper() for k in skip_keywords): continue
            
            # Un título suele estar en MAYÚSCULAS o empezar una pregunta
            if line.isupper() or "¿" in line:
                topic_candidates.append(line)
                if len(line) > 5: break # Encontramos el título principal
        
        # El primer candidato suele ser el tema (ej: "ARGUMENTOS" o "¿QUÉ ES LA LÓGICA?")
        if topic_candidates:
            # Limpiar de números de página o ruidos
            title = topic_candidates[0].replace("1.", "").replace("2.", "").strip()
            return title[:100] # Limitar longitud
        
        return f"Tema Semana {week_num}"
    except Exception as e:
        print(f"Error procesando {file_path}: {e}")
        return None

def main():
    print("--- Iniciando Ingesta Masiva UNSA 2025 ---")
    
    # Obtener materias de la DB para mapear IDs
    subjects_res = supabase.table("subjects").select("id", "code").execute()
    db_subjects = {s['code']: s['id'] for s in subjects_res.data}
    
    files = os.listdir(PDF_DIR)
    
    # Procesar archivos de "Palabras clave" (S1 - S10)
    # Ejemplos: "S1 - FILOSOFIA (1).pdf", "S10 - BIOLOGIA.pdf"
    pattern = re.compile(r"S(\d+)\s*-\s*([^(\n.]+?)(?:\s*\(.*\))?\.pdf")
    
    count = 0
    for filename in files:
        if filename.endswith(".pdf") and filename.startswith("S"):
            match = pattern.search(filename)
            if match:
                week_num = int(match.group(1))
                pdf_subject_name = match.group(2).strip().upper()
                
                # Mapear a código de materia
                subject_code = SUBJECT_MAP.get(pdf_subject_name)
                
                if not subject_code or subject_code not in db_subjects:
                    # Intento de búsqueda parcial si no hay match exacto
                    matched_code = None
                    for k, v in SUBJECT_MAP.items():
                        if k in pdf_subject_name or pdf_subject_name in k:
                            matched_code = v
                            break
                    if matched_code:
                        subject_code = matched_code
                    else:
                        print(f"Skipping unknown subject: {pdf_subject_name} in {filename}")
                        continue
                
                subject_id = db_subjects[subject_code]
                file_path = os.path.join(PDF_DIR, filename)
                
                topic_name = extract_topics_from_pdf(file_path, week_num)
                if topic_name:
                    # Reparar caracteres que suelen romperse en Windows (usando escapes para evitar mangling del editor)
                    # \u00d3 = Ó, \u00cd = Í, \u00c1 = Á, \u00c9 = É, \u00da = Ú
                    topic_name = topic_name.replace('\ufffd', ' ')
                    topic_name = topic_name.replace('Ó', '\u00d3').replace('Í', '\u00cd').replace('Á', '\u00c1')
                    
                    # Upsert topic
                    data = {
                        "subject_id": subject_id,
                        "week_number": week_num,
                        "name": topic_name
                    }
                    try:
                        supabase.table("topics").upsert(data, on_conflict="subject_id,week_number").execute()
                        # Usar print seguro para Windows
                        try:
                            print(f"Ingestado: {subject_code} S{week_num} -> {topic_name}")
                        except:
                            print(f"Ingestado: {subject_code} S{week_num}")
                        count += 1
                    except Exception as e:
                        print(f"Error upserting {subject_code} S{week_num}: {e}")

    print(f"--- Ingesta completada total: {count} temas ---")

if __name__ == "__main__":
    main()
