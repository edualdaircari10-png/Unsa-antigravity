
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

PHILO_CURRICULUM = {
    1: {
        "name": "Introducción a la Filosofía",
        "subtopics": [
            "Etimología y definición de Filosofía",
            "Orígenes de la filosofía (Asombro, Situaciones límite)",
            "Características: Universal, Problemática, Crítica, Radical",
            "Disciplinas filosóficas: Ontología, Gnoseología, Axiología, Ética",
            "El paso del mito al logos"
        ]
    },
    2: {
        "name": "Lógica y Argumentación",
        "subtopics": [
            "Concepto de Lógica y su objeto de estudio",
            "Principios lógicos (Identidad, No contradicción, Tercio excluido)",
            "Falacias no formales (Ad hominem, Ad baculum, Ad verecundiam)",
            "Lenguaje y pensamiento",
            "Breve historia de la lógica (Aristóteles, Boole, Frege)"
        ]
    },
    3: {
        "name": "Lógica Proposicional",
        "subtopics": [
            "Proposiciones: Simples y compuestas",
            "Conectores lógicos y tablas de verdad",
            "Formalización de enunciados",
            "Tautología, contingencia y contradicción",
            "Lógica de clases y silogismos"
        ]
    },
    4: {
        "name": "Gnoseología y Epistemología",
        "subtopics": [
            "El conocimiento: Elementos y características",
            "Problemas del conocimiento (Posibilidad, Origen, Esencia)",
            "Definición y funciones de la Ciencia",
            "El método científico: Pasos y características",
            "Clasificación de las ciencias"
        ]
    },
    5: {
        "name": "Filosofía Política",
        "subtopics": [
            "El Estado: Origen y teorías contratualistas (Hobbes, Locke, Rousseau)",
            "Formas de gobierno y Democracia",
            "Poder, autoridad y legitimidad",
            "Justicia y Derechos Humanos",
            "Relación entre ética y política"
        ]
    },
    6: {
        "name": "Ética y Moral",
        "subtopics": [
            "Definición y diferencias entre ética y moral",
            "La persona moral y la acción moral",
            "Libertad y responsabilidad moral",
            "Teorías éticas (Eudemonismo, Hedonismo, Formalismo kantiano)",
            "El imperativo categórico"
        ]
    },
    7: {
        "name": "Problemas Éticos Contemporáneos",
        "subtopics": [
            "La Bioética y sus principios",
            "Problemas éticos: Aborto, Eutanasia, Clonación",
            "Ética ambiental y desarrollo sostenible",
            "Interdisciplinariedad en la resolución de problemas éticos",
            "Globalización y ética"
        ]
    },
    8: {
        "name": "Antropología Filosófica",
        "subtopics": [
            "El problema del origen del hombre",
            "Teorías: Evolucionismo vs Creacionismo",
            "La esencia del hombre (Espiritualismo, Materialismo, Dualismo)",
            "El hombre como ser social y simbólico",
            "Sentido de la existencia humana"
        ]
    },
    9: {
        "name": "Ética y Ciudadanía",
        "subtopics": [
            "Ciudadanía: Concepto y dimensiones",
            "Virtudes ciudadanas y participación pública",
            "Identidad y multiculturalidad",
            "Democracia participativa y Estado de Derecho",
            "Desafíos de la ciudadanía en el siglo XXI"
        ]
    },
    10: {
        "name": "Axiología",
        "subtopics": [
            "¿Qué es el valor? Características (Polaridad, Jerarquía)",
            "El juicio de valor vs Juicio de existencia",
            "Clasificación de los valores (Religiosos, Éticos, Estéticos, Económicos)",
            "Teorías axiológicas: Objetivismo y Subjetivismo",
            "La crisis de valores en la sociedad actual"
        ]
    }
}

def seed_philo():
    print("--- 🧠 Iniciando Expansión Granular: FILOSOFÍA ---")
    
    # 1. Obtener ID de Filosofía
    sub_res = supabase.table("subjects").select("id").eq("code", "FIL").single().execute()
    if not sub_res.data:
        print("Error: Materia FIL no encontrada")
        return
    fil_id = sub_res.data['id']

    for week, data in PHILO_CURRICULUM.items():
        # 2. Upsert Topic
        topic_data = {
            "subject_id": fil_id,
            "week_number": week,
            "name": data["name"]
        }
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        # 3. Vincular Recursos (PDFs oficiales detectados)
        resources = []
        # En la inspección vimos: S1 - FILOSOFIA (1).pdf, S2 - FILOSOFIA (1).pdf, S3 - FILOSOFIA.pdf, etc.
        filename = f"S{week} - FILOSOFIA.pdf"
        if week in [1, 2]: # Basado en la inspección visual previa
            filename = f"S{week} - FILOSOFIA (1).pdf"
        
        # Verificar si existe antes de linkear (opcional, pero mejor)
        resources.append({"topic_id": topic_id, "type": "practica", "file_path": filename})
        # Teoría general
        resources.append({"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - FILOSOFIA.pdf"})

        try:
            supabase.table("topic_resources").upsert(resources).execute()
        except Exception as e:
            print(f"   ! Error vinculando recursos: {e}")

        # 4. Insert Subtopics
        sub_list = []
        for i, sub_name in enumerate(data["subtopics"]):
            sub_list.append({
                "topic_id": topic_id,
                "name": sub_name,
                "sort_order": i + 1
            })
        
        try:
            # Primero limpiar para evitar duplicados si re-seedeamos
            supabase.table("subtopics").delete().eq("topic_id", topic_id).execute()
            supabase.table("subtopics").insert(sub_list).execute()
            print(f"   + {len(sub_list)} subtemas añadidos.")
        except Exception as e:
            print(f"   ! Error insertando subtemas: {e}")

if __name__ == "__main__":
    seed_philo()
