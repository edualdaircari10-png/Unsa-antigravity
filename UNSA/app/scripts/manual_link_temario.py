
import os
import sys
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')

# Setup
url = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

def list_temarios():
    print("\n--- Listado de Temarios (Semana 0) ---")
    res = supabase.table("topics").select("id, name, subjects(name)").eq("week_number", 0).execute()
    for row in res.data:
        subject = row.get("subjects", {}).get("name", "N/A")
        print(f"ID: {row['id']} | Materia: {subject} | Nombre: {row['name']}")

def link_pdf(topic_id, pdf_name):
    print(f"\nVinculando {pdf_name} al topic {topic_id}...")
    # Primero limpiar existentes si los hay de tipo teoria
    supabase.table("topic_resources").delete().eq("topic_id", topic_id).eq("type", "teoria").execute()
    
    # Insertar el nuevo
    res = supabase.table("topic_resources").insert({
        "topic_id": topic_id,
        "type": "teoria",
        "file_path": pdf_name
    }).execute()
    
    if res.data:
        print("✅ ¡Vinculación exitosa!")
    else:
        print("❌ Error al vincular.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        list_temarios()
        print("\nUso: python scripts/manual_link_temario.py [TOPIC_ID] [NOMBRE_PDF]")
        print("Ejemplo: python scripts/manual_link_temario.py bad40598-a68e-4769-8c27-eac9afa3dc72 \"S1 - RAZ LOGICO.pdf\"")
    else:
        link_pdf(sys.argv[1], sys.argv[2])
