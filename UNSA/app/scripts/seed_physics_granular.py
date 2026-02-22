
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

FIS_CURRICULUM = {
    1: {
        "name": "Análisis Vectorial",
        "subtopics": ["Magnitudes Escalares y Vectoriales", "Elementos de un vector: Módulo, Dirección, Sentido", "Métodos: Triángulo, Paralelogramo y Polígono", "Componentes cartesianos y Vector Unitario", "Producto Escalar y Propiedades"]
    },
    2: {
        "name": "Cinemática en una Dimensión",
        "subtopics": ["Movimiento Mecánico y Cinemática", "Movimiento Rectilíneo (M.R.U.)", "M.R.U. Variado (M.R.U.V.): Rapidez y Tiempo", "Aceleración y Ecuaciones del movimiento", "Tiempo de cruce y Proyecciones"]
    },
    3: {
        "name": "Movimiento en un Plano",
        "subtopics": ["Movimiento Semiparabólico (Lanzamiento horizontal)", "Movimiento Parabólico: Ángulo de elevación", "Alcances iguales y complementarios", "Trayectoria bajo gravedad", "Movimiento Circular: Trayectorias curvas"]
    },
    4: {
        "name": "Leyes de Newton y Estática",
        "subtopics": ["Estática: Condiciones de equilibrio", "Leyes de Newton: Inercia y Acción/Reacción", "Fuerzas: Tensión, Compresión y Elástica", "Primera condición de equilibrio (F neta = 0)", "Teorema de Lamy y Poleas"]
    },
    5: {
        "name": "Dinámica Lineal y Sistemas",
        "subtopics": ["Segunda Ley de Newton (F = m*a)", "Concepto de Masa Inercial", "Dinámica Lineal en trayectorias rectilíneas", "Máquina de Atwood: Análisis de poleas", "Dinámica aplicada a sistemas de varios cuerpos"]
    },
    6: {
        "name": "Trabajo, Energía y Conservación",
        "subtopics": ["Trabajo Mecánico (F x d x cosθ)", "Energía Cinética y Potencial (Ep, Ee)", "Teorema del Trabajo Neto y Energía", "Fuerzas Conservativas vs No Conservativas", "Principio de Conservación de la Energía Mecánica"]
    },
    7: {
        "name": "Estática de Fluidos",
        "subtopics": ["Definición de Fluido: Líquidos y Gases", "Propiedades: Viscosidad y Presión", "Presión en fluidos en reposo", "Principio de Arquímedes y Empuje", "Reacciones en cuerpos sumergidos"]
    },
    8: {
        "name": "Calor y Termodinámica",
        "subtopics": ["Temperatura y Energía Cinética promedio", "Dilatación Lineal, Superficial y Volumétrica", "Calorimetría: Calor específico y sensible", "Mecanismos: Conducción, Convección y Radiación", "Equilibrio Térmico y Cambios de fase"]
    },
    9: {
        "name": "Electrostática",
        "subtopics": ["Carga Eléctrica y Conservación", "Ley de Coulomb: Fuerza entre cargas", "Campo Eléctrico: Carga fuente", "Capacitancia: Energía almacenada en capacitores", "Capacitores en Serie y Paralelo"]
    },
    10: {
        "name": "Electrodinámica y Circuitos",
        "subtopics": ["Corriente Eléctrica: Diferencia de potencial", "Ley de Ohm y Resistencia (Ley de Pouillet)", "Fuentes de Voltaje y Fuerza Electromotriz", "Reglas de Kirchhoff: Nodos y Mallas", "Efecto Joule y Teorema de la Trayectoria"]
    }
}

def seed_fisica():
    print("--- ⚡ Iniciando Expansión Granular: FÍSICA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "FIS").single().execute()
    if not sub_res.data:
        print("Error: Materia FIS no encontrada")
        return
    fis_id = sub_res.data['id']

    for week, data in FIS_CURRICULUM.items():
        topic_data = {"subject_id": fis_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - FISICA.pdf"
        if week in [1]: filename = f"S{week} - FISICA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - FISICA.pdf"}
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
    seed_fisica()
