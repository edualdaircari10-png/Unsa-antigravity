
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

LEN_CURRICULUM = {
    1: {
        "name": "Lenguaje: Definición y Funciones",
        "subtopics": ["Lenguaje: Definición y facultad humana", "Características: Social, Simbólico, Cultural", "Características: Sistemático y Diasistema", "Funciones: Referencial, Expresiva y Apelativa", "Funciones: Fática, Metalingüística y Poética"]
    },
    2: {
        "name": "Planos del Lenguaje y Niveles de Lengua",
        "subtopics": ["Plano 1: Lengua (Sistema de signos)", "Niveles: Superestándar, Estándar y Subestándar", "Jerga y modalidades de grupo", "Plano 2: Habla (Acto individual)", "Idioma: Lengua oficial y normas estatal"]
    },
    3: {
        "name": "Diversidad Lingüística del Perú",
        "subtopics": ["Lenguas en el Perú: Amerindias y no amerindias", "Lenguas Andinas: Quechua y Familia Aru", "Lenguas Amazónicas: 17 familias lingüísticas", "Multilingüismo y las 48 lenguas originarias", "Preservación y realidad sociocultural"]
    },
    4: {
        "name": "La Comunicación y sus Tipos",
        "subtopics": ["Definición y Proceso de transmisión", "Elementos: Emisor, Receptor, Canal, Contexto", "Dificultades y Barreras comunicativas", "Comunicación Lingüística: Oral y Escrita", "No lingüística: Paralingüística y Proxémica"]
    },
    5: {
        "name": "Pragmática y Kinésica",
        "subtopics": ["Kinésica y Lenguaje Corporal", "Icónica-Simbólica: Indicios y Símbolos", "Pragmática: Análisis del uso del lenguaje", "Actos de Habla: Locutivo, Ilocutivo y Perlocutivo", "Intención: Actos directos e indirectos"]
    },
    6: {
        "name": "Lingüística del Texto",
        "subtopics": ["El Texto como unidad comunicativa", "Propiedad 1: Cohesión y vinculación", "Propiedad 2: Adecuación e Intencionalidad", "Estructura del Texto: Tema (conocido)", "Estructura del Texto: Rema (nuevo)"]
    },
    7: {
        "name": "Ortografía: Acento y Tilde",
        "subtopics": ["Acento Prosódico y Ortográfico", "La Tilde: Regla general (Tópica)", "Tilde Robúrica (Hiato acentual)", "Tilde Diacrítica en monosílabos", "Tilde diacrítica en enfáticos"]
    },
    8: {
        "name": "Signos Ortográficos y Mayúsculas",
        "subtopics": ["Uso de Mayúsculas: Puntuación y Propios", "Signos de Puntuación: El Punto y la Coma", "Coma: Apositiva, Elíptica e Hiperbática", "Puntos suspensivos, Comillas y Paréntesis", "Signos de Interrogación y Exclamación"]
    },
    9: {
        "name": "Categorías Gramaticales I",
        "subtopics": ["Sustantivo: Género, número y pluralización", "Adjetivo: Calificativos y determinativos", "Determinantes: Artículos definidos e indefinidos", "Verbo: Flexiones y Tiempo", "Núcleo del Predicado y Perífrasis verbales"]
    },
    10: {
        "name": "Sintaxis y Escritura Académica",
        "subtopics": ["Anatomía de la Oración: Sujeto y Predicado", "APA: Formato, fuentes y títulos", "Textos Académicos: Tesis y Artículo científico", "Documentos: Oficio, CV y Memorando", "Comunicación Moderna: Textos multimodales"]
    }
}

def seed_lenguaje():
    print("--- ✍️ Iniciando Expansión Granular: LENGUAJE ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "LEN").single().execute()
    if not sub_res.data:
        print("Error: Materia LEN no encontrada")
        return
    len_id = sub_res.data['id']

    for week, data in LEN_CURRICULUM.items():
        topic_data = {"subject_id": len_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - LENGUAJE.pdf"
        if week in [1, 2, 3]: filename = f"S{week} - LENGUAJE (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - LENGUAJE.pdf"}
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
    seed_lenguaje()
