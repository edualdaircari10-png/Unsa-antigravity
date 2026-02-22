
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
supabase: Client = create_client(os.getenv("NEXT_PUBLIC_SUPABASE_URL"), os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY"))

def check_everything():
    # 1. ¿Hay algun subtema con contenido?
    res = supabase.table("subtopics").select("id, name, content").execute()
    total = len(res.data)
    with_content = [r for r in res.data if r['content'] is not None]
    print(f"Subtemas totales: {total}")
    print(f"Subtemas con contenido: {len(with_content)}")
    if with_content:
        print(f"Ejemplo: {with_content[0]['name']}")

    # 2. ¿Hay subjects?
    res_s = supabase.table("subjects").select("id, code, name, cheat_sheet").execute()
    print(f"Materias totales: {len(res_s.data)}")
    for s in res_s.data:
        if s['cheat_sheet']:
            print(f"- {s['code']} tiene Formulario ({len(s['cheat_sheet'])} chars)")

if __name__ == "__main__":
    check_everything()
