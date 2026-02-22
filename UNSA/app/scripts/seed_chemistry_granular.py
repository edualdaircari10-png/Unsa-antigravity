
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

QUI_CURRICULUM = {
    1: {
        "name": "La Materia y sus Propiedades",
        "subtopics": ["Materia: Sustancias puras y Mezclas", "Estado de la Materia: Clásicos y Plasma", "Propiedades Físicas: Extensivas e Intensivas", "Cambios de Estado y Fenómenos Químicos", "Métodos de separación de mezclas"]
    },
    2: {
        "name": "Estructura Atómica y Configuración",
        "subtopics": ["Átomo: Partículas subatómicas y Núclidos", "Radiactividad: Fusión y fisión nuclear", "Modelo Atómico actual y números cuánticos", "Configuración Electrónica: Aufbau, Pauli, Hund", "Iones: Cationes, Aniones e Isoelectrónicos"]
    },
    3: {
        "name": "Tabla Periódica y Propiedades",
        "subtopics": ["Ley Periódica y Ley de Moseley", "Clasificación: Grupos, Familias y Periodos", "Ubicación de elementos por configuración", "Radio Atómico y Radio Iónico", "Electronegatividad y Energía de ionización"]
    },
    4: {
        "name": "Enlace Químico y Fuerzas Intermoleculares",
        "subtopics": ["Regla del octeto y estabilidad electrónica", "Enlace Iónico: Propiedades y transferencia", "Enlace Covalente: Polar, No polar y Múltiple", "Enlace Metálico y Ductilidad", "Fuerzas de Van der Waals y Puente de Hidrógeno"]
    },
    5: {
        "name": "Compuestos Inorgánicos",
        "subtopics": ["Óxidos: Básicos, Ácidos y Anfóteros", "Hidruros: Metálicos e Hidrácidos", "Hidróxidos y Ácidos Oxoácidos", "Sales Oxisales y Haloideas", "Valencia y Estado de Oxidación"]
    },
    6: {
        "name": "Reacciones Químicas y Balanceo",
        "subtopics": ["Ecuación Química: Reactivos y Productos", "Tipos: Síntesis, Descomposición y Desplazamiento", "Reacciones REDOX y Dismutación", "Balanceo por Tanteo (Simple inspección)", "Balanceo por Método REDOX"]
    },
    7: {
        "name": "Estequiometría",
        "subtopics": ["Mol: Número de Avogadro y Masa molar", "Unidades Químicas y Volumen molar (C.N.)", "Fórmula Empírica y Fórmula Molecular", "Cálculos estequiométricos masa-masa", "Leyes Ponderales (Lavoisier/Proust)"]
    },
    8: {
        "name": "Química Orgánica I: Hidrocarburos",
        "subtopics": ["Carbono: Tetravalencia y Autosaturación", "Hibridaciones sp3, sp2 y sp", "Fórmulas: Global, Desarrollada y Topográfica", "Alcanos, Alquenos y Alquinos", "Nomenclatura IUPAC y común"]
    },
    9: {
        "name": "Hidrocarburos Cíclicos y Aromáticos",
        "subtopics": ["Cicloalcanos y Cicloalquenos", "El Benceno y sus derivados aromáticos", "Naftaleno, Antraceno y Fenantreno", "Isomería estructural básica", "Impacto ambiental de hidrocarburos"]
    },
    10: {
        "name": "Funciones Oxigenadas",
        "subtopics": ["Alcoholes: Clasificación y Nomenclatura", "Aldehídos y Cetonas: Grupo Carbonilo", "Ácidos Carboxílicos: Grupo Carboxilo", "Ésteres y Reacción de Esterificación", "Compuestos oxigenados de importancia biológica"]
    }
}

def seed_quimica():
    print("--- 🧪 Iniciando Expansión Granular: QUÍMICA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "QUI").single().execute()
    if not sub_res.data:
        print("Error: Materia QUI no encontrada")
        return
    qui_id = sub_res.data['id']

    for week, data in QUI_CURRICULUM.items():
        topic_data = {"subject_id": qui_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - QUIMICA.pdf"
        if week in [1, 2]: filename = f"S{week} - QUIMICA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - QUIMICA.pdf"}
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
    seed_quimica()
