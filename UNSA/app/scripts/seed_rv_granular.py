
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

RV_CURRICULUM = {
    1: {
        "name": "Comprensión Lectora I",
        "subtopics": ["Definición y Proceso Lector", "Estrategias: Subrayado y Sumillado", "Nivel Literal e Inferencial", "Tipos de Preguntas: Tema e Idea Principal", "Términos y locuciones contextuales"]
    },
    2: {
        "name": "Comprensión Lectora II: Estrategias Avanzadas",
        "subtopics": ["Preguntas de Extrapolación", "Relaciones lógicas: Causa-consecuencia", "Oposición y Semejanza en el texto", "Puntos de discrepancia y acuerdo", "Resumen e integración de información"]
    },
    3: {
        "name": "Teoría del Texto",
        "subtopics": ["Estructura Interna: Tema, IP y Título", "Tipos de Texto: Propósito (Expositivo, Arg)", "Tipología: Formato (Continuo, Discontinuo)", "Referencia Endofórica: Anáfora y Catáfora", "Sustitución Léxica y Elipsis"]
    },
    4: {
        "name": "Etimología: Raíces y Afijos",
        "subtopics": ["Lexema y Morfemas derivativos", "Raíces y Prefijos Griegos", "Raíces y Prefijos Latinos", "Sufijos Griegos y Latinos", "Locuciones Latinas (sine qua non, etc.)"]
    },
    5: {
        "name": "Sinonimia y Antonimia Contextual",
        "subtopics": ["Sinonimia Denotativa (Directa/Indirecta)", "Sinonimia Connotativa y Metáfora", "Antonimia Contextual Connotativa", "Recursos: Eufemismo y Metonimia", "Sociolectos y Jergas técnicas"]
    },
    6: {
        "name": "Conectores Lógicos y Marcadores",
        "subtopics": ["Conectores: Opositivos y Causales", "Consecutivos, Condicionales y Aditivos", "Marcadores de Reformulación y Orden", "Casos especiales: porque/por qué/porqué", "Si no vs Sino / Asimismo"]
    },
    7: {
        "name": "Oraciones Incompletas y Analogías I",
        "subtopics": ["Oraciones: Criterios de gramaticalidad", "Criterios semánticos y contextuales", "Analogías: Principio de necesidad lógica", "Analogías Horizontales y Verticales", "Tipos: Sinonimia, Parte-Todo, Causa-Efecto"]
    },
    8: {
        "name": "Analogías II y Término Excluido",
        "subtopics": ["Tipos: Simbolismo, Contigüidad y Función", "Relaciones de Sujeto-Instrumento/Autor-Obra", "Término Excluido: Campo semántico", "Criterios: Impertinencia y Redundancia", "Relaciones: Género a Especie"]
    },
    9: {
        "name": "Información Eliminada y Reordenamiento",
        "subtopics": ["Exclusión: Criterio de Redundancia", "Exclusión: Criterio de Impertinencia y Contradicción", "Reordenamiento: Criterio Cronológico", "Reordenamiento: Criterio Proceso (Pasos)", "Reordenamiento: Estructura Científica (I-D-C)"]
    },
    10: {
        "name": "Inclusión de Enunciados y Coherencia",
        "subtopics": ["Inclusión: Progresión Temática", "Coherencia y Pertinencia textual", "Integración semántica de fragmentos", "Estrategia para completar textos acabados", "Revisión final de Aptitud Verbal"]
    }
}

def seed_rv():
    print("--- 📚 Iniciando Expansión Granular: RAZ. VERBAL ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "RV").single().execute()
    if not sub_res.data:
        print("Error: Materia RV no encontrada")
        return
    rv_id = sub_res.data['id']

    for week, data in RV_CURRICULUM.items():
        topic_data = {"subject_id": rv_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - VERBAL.pdf"
        if week in [1, 2, 3]: filename = f"S{week} - RAZONAMIENTO VERBAL (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - VERBAL.pdf"}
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
    seed_rv()
