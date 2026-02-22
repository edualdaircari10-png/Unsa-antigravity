
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

RM_CURRICULUM = {
    1: {
        "name": "Ecuaciones e Inecuaciones",
        "subtopics": ["Traducción de lenguaje literal a matemático", "Planteo de Ecuaciones", "Inecuaciones: desigualdades literales", "Modelado de situaciones reales", "Problemas de aplicación directa"]
    },
    2: {
        "name": "Problemas sobre Edades",
        "subtopics": ["Tiempos: Pasado, Presente y Futuro", "Relación entre sujetos y edades", "Ecuaciones aplicadas a edades", "Cuadro de tiempos y variables", "Diferencia de edades constante"]
    },
    3: {
        "name": "Progresiones y Sucesiones",
        "subtopics": ["Progresión Aritmética: Ley y razón", "Progresión Geométrica: Razón y convergencia", "Sucesiones numéricas y alfabéticas", "Término enésimo y sumatorias", "Problemas de sucesiones aplicadas"]
    },
    4: {
        "name": "Criptoaritmética y Operaciones",
        "subtopics": ["Reconstrucción de sumas y restas", "Multiplicación y División con símbolos", "Lógica de cifras y acarreo", "Criptogramas numéricos", "Habilidades operativas"]
    },
    5: {
        "name": "Fracciones y Porcentajes",
        "subtopics": ["Fracciones: Numerador, Denominador y Parte-Todo", "Operaciones con fracciones", "Porcentajes: Aplicaciones prácticas", "Aumentos y Descuentos sucesivos", "Variaciones porcentuales"]
    },
    6: {
        "name": "MCD, MCM y Conjuntos",
        "subtopics": ["Máximo Común Divisor (MCD)", "Mínimo Común Múltiplo (MCM)", "Conjuntos: Relación de pertenencia e inclusión", "Operaciones entre conjuntos", "Diagramas de Venn-Euler"]
    },
    7: {
        "name": "Análisis Combinatorio I",
        "subtopics": ["Principio de Adición y Multiplicación", "Factoriales: Definición y uso", "Permutaciones: Importancia del orden", "Permutación Circular y con Repetición", "Técnicas de conteo fundamentales"]
    },
    8: {
        "name": "Combinaciones y Probabilidad",
        "subtopics": ["Combinaciones: Grupos sin orden", "Propiedades de las combinaciones", "Probabilidad básica e incertidumbre", "Probabilidad Condicional", "Modelado de sucesos aleatorios"]
    },
    9: {
        "name": "Magnitudes y Razones",
        "subtopics": ["Razones Aritméticas y Geométricas", "Proporciones Discretas y Continuas", "Media Diferencial y Media Proporcional", "Reparto Proporcional", "Regla de Tres Simple y Compuesta"]
    },
    10: {
        "name": "Promedios, Tablas y Operadores",
        "subtopics": ["Promedios: Aritmético, Geométrico y Armónico", "Operadores Binarios y No Binarios", "Tablas y Gráficos Estadísticos", "Medidas de Tendencia Central (Mediana)", "Estadística Descriptiva básica"]
    }
}

def seed_rm():
    print("--- 🧮 Iniciando Expansión Granular: RAZ. MATEMÁTICO ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "RM").single().execute()
    if not sub_res.data:
        print("Error: Materia RM no encontrada")
        return
    rm_id = sub_res.data['id']

    for week, data in RM_CURRICULUM.items():
        topic_data = {"subject_id": rm_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - MATEMATICO.pdf"
        if week in [1, 2, 3]: filename = f"S{week} - RAZONAMIENTO MATEMATICO (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - MATEMATICO.pdf"}
        ]
        try: supabase.table("topic_resources").upsert(resources).execute()
        except: pass

        sub_list = [{"topic_id": topic_id, "name": name, "sort_order": i+1} for i, name in enumerate(data["subtopics"])]
        try:
            supabase.table("subtopics").delete().eq("topic_id", topic_id).execute()
            supabase.table("subtopics").insert(sub_list).execute()
            print(f"   + {len(sub_list)} subtemas.")
        except Exception as e: print(f"   ! Error: {e}")

if __name__ == "__main__":
    seed_rm()
