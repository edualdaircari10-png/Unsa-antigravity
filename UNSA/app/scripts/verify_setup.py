
import os
import sys
from supabase import create_client, Client
from dotenv import load_dotenv

# Force UTF-8 for output
import io
sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8')

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

def verify():
    print("--- Verificando Tablas ---")
    try:
        res = supabase.table("subtopics").select("id").limit(1).execute()
        print("OK: Tabla 'subtopics' existe.")
    except Exception as e:
        print(f"ERR: Tabla 'subtopics' no encontrada o sin acceso: {e}")

    try:
        res = supabase.table("topic_resources").select("id").limit(1).execute()
        print("OK: Tabla 'topic_resources' existe.")
    except Exception as e:
        print(f"ERR: Tabla 'topic_resources' no encontrada o sin acceso: {e}")

    print("\n--- Buscando Archivos de Biologia ---")
    base_path = "c:/Users/edu/UNSA"
    if os.path.exists(base_path):
        files = os.listdir(base_path)
        bio_files = [f for f in files if "BIOLOGIA" in f.upper()]
        for f in sorted(bio_files):
            print(f"- {f}")
    else:
        print(f"Directorio no encontrado: {base_path}")

if __name__ == "__main__":
    verify()
