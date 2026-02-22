
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
supabase: Client = create_client(os.getenv("NEXT_PUBLIC_SUPABASE_URL"), os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY"))

def check_content():
    # Buscar subtemas que tengan contenido
    res = supabase.table("subtopics").select("name, content, topic_id").not_.is_("content", "null").limit(5).execute()
    if res.data:
        print(f"Encontrados {len(res.data)} subtemas con contenido:")
        for st in res.data:
            print(f"- {st['name']}: {len(st['content'])} caracteres")
    else:
        print("No se encontró contenido en subtemas.")

    # Verificar subjects para cheat_sheet
    res_s = supabase.table("subjects").select("name, cheat_sheet").neq("cheat_sheet", "null").execute()
    print(f"\nMaterias con Formulario: {[s['name'] for s in res_s.data]}")

if __name__ == "__main__":
    check_content()
