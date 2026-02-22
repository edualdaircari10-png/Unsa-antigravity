
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

HIS_CURRICULUM = {
    1: {
        "name": "La Historia y Hominización",
        "subtopics": ["Concepto y utilidad de la Historia", "Fuentes: Primarias, Secundarias y Tipología", "Periodificación: Universal y del Perú", "Proceso de Hominización: Logros biológicos", "Primeros Humanos: Habilis, Erectus, Sapiens"]
    },
    2: {
        "name": "Revolución Neolítica y Mesopotamia",
        "subtopics": ["Revolución Neolítica: Agricultura y Sedentarismo", "Mesopotamia: Ubicación y Etapas", "Código de Hammurabi y Escritura cuneiforme", "Aportes: Zigurat y sistema sexagesimal", "Organización social sumerio-acadia"]
    },
    3: {
        "name": "Egipto y Civilizaciones Clásicas",
        "subtopics": ["Egipto: El Nilo y Faraón", "Cultura Egipcia: Pirámides y Escritura", "Grecia: Polis (Atenas y Esparta)", "Roma: Clases sociales y República", "Legado Clásico: Derecho Romano y Filosofía"]
    },
    4: {
        "name": "Poblamiento de América y Andes Centrales",
        "subtopics": ["Teorías de Poblamiento: Clovis vs Temprano", "Caral: Civilización más antigua", "Chavín: Unificación religiosa", "Paracas: Trepanaciones y fardos funerarios", "Moche y Nasca: Estados regionales"]
    },
    5: {
        "name": "Edad Media y Expansión Árabe",
        "subtopics": ["Caída de Roma e Invasiones Bárbaras", "Imperio Bizantino: Justiniano", "El Islam: Mahoma y el Corán", "Expansión Árabe: Califatos y Aportes", "Organización Feudal: Vasallaje y Estamentos"]
    },
    6: {
        "name": "Renacimiento y Grandes Viajes",
        "subtopics": ["Renacimiento Urbano y la Burguesía", "Humanismo y Renacimiento Cultural", "Inventos: La Imprenta y Brújula", "Grandes Descubrimientos: Viajes de Colón", "Circunnavegación y Nuevas Rutas"]
    },
    7: {
        "name": "Reforma, Absolutismo e Ilustración",
        "subtopics": ["La Reforma Protestante: Lutero y Calvino", "Antiguo Régimen: Absolutismo Monárquico", "La Ilustración: El poder de la razón", "Independencia de las 13 Colonias", "Revolución Francesa: Fin del Absolutismo"]
    },
    8: {
        "name": "Tahuantinsuyo y el Virreinato",
        "subtopics": ["Tahuantinsuyo: Pachacútec y Expansión", "Principios Inca: Reciprocidad y Redistribución", "Invasión al Tahuantinsuyo: Captura de Atahualpa", "Virreinato: Organización política y económica", "Rol de la Iglesia y Reformas Borbónicas"]
    },
    9: {
        "name": "Independencia al Siglo XIX",
        "subtopics": ["Independencia del Perú: San Martín y Bolívar", "Primer Militarismo y Caudillismo", "Confederación Perú-Boliviana", "Prosperidad Falaz: La Era del Guano", "Segunda Revolución Industrial e Imperialismo"]
    },
    10: {
        "name": "Guerras Mundiales a la Actualidad",
        "subtopics": ["Primera Guerra Mundial y Periodo Entreguerras", "Segunda Guerra Mundial y Holocausto", "Guerra Fría y Mundo Bipolar", "El Oncenio de Leguía y la Patria Nueva", "Historia reciente: Del conflicto interno al siglo XXI"]
    }
}

def seed_historia():
    print("--- ⚔️ Iniciando Expansión Granular: HISTORIA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "HIS").single().execute()
    if not sub_res.data:
        print("Error: Materia HIS no encontrada")
        return
    his_id = sub_res.data['id']

    for week, data in HIS_CURRICULUM.items():
        topic_data = {"subject_id": his_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - HISTORIA.pdf"
        if week in [1, 2]: filename = f"S{week} - HISTORIA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - HISTORIA.pdf"}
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
    seed_historia()
