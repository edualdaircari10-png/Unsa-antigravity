
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

GEO_CURRICULUM = {
    1: {
        "name": "La Geografía como Ciencia",
        "subtopics": ["Definición y Objeto de estudio (Geosistema)", "Abordajes: Multidisciplinario y TICs (SIG)", "Enfoques: Ecológico, Corológico y Sistémico", "El Espacio Geográfico: Territorio y Lugar", "Dinamismo: Hechos, Fenómenos y Agentes"]
    },
    2: {
        "name": "El Mar y Relieve Peruano",
        "subtopics": ["Mar Peruano: Humboldt y biodiversidad", "Relieve: Influencia de los Andes", "Costa: Tablazos y depresiones", "Sierra: Vulcanismo y valles", "Morfología Marina"]
    },
    3: {
        "name": "Las Ocho Regiones Naturales",
        "subtopics": ["Clasificación de Pulgar Vidal", "Chala, Yunga y Quechua", "Suni, Puna y Janca", "Rupa Rupa y Omagua", "Factores altitudinales y toponimia"]
    },
    4: {
        "name": "Ecorregiones del Perú",
        "subtopics": ["Propuesta de Antonio Brack Egg", "Mar Tropical y Mar Frío", "Desierto del Pacífico y Bosques", "Serranía Esteparia y Páramo", "Selva Alta, Baja y Sabana de Palmeras"]
    },
    5: {
        "name": "ANPs y Fronteras",
        "subtopics": ["Áreas Naturales Protegidas (ANP)", "Conservación de la biodiversidad", "Límites, delimitación y demarcación", "Fronteras y desarrollo", "Integración fronteriza"]
    },
    6: {
        "name": "Geografía de América y Europa",
        "subtopics": ["América: Relieve (Rocosas) e Hidrografía", "Zonas climáticas de América", "Europa: Organización política (49 estados)", "Rasgos físicos de Europa", "Límites continentales"]
    },
    7: {
        "name": "Geografía de Asia y África",
        "subtopics": ["Asia: Contrastes de relieve y petróleo", "Riqueza minera en Oriente Medio", "África: Ubicación hemisférica", "Dinámica poblacional en África", "Crecimiento urbano africano"]
    },
    8: {
        "name": "Cartografía y Tecnologías",
        "subtopics": ["Geodesia: Líneas y coordenadas", "Latitud, Longitud y sistema UTM", "Cartografía: Escalas y Proyecciones", "Mapas Temáticos y Coremas", "Sistemas: GPS y Google Earth"]
    },
    9: {
        "name": "Población y Cuencas",
        "subtopics": ["Demografía: Indicadores del Perú", "Migraciones y distribución", "Gestión de Cuencas Hidrográficas", "Uso sostenible del agua", "Contaminación de recursos hídricos"]
    },
    10: {
        "name": "Recursos y Cambio Climático",
        "subtopics": ["Recursos Naturales y oferta natural", "Cambio Climático y Efecto Invernadero", "Riesgos Naturales: Geodinámica interna", "Meteorización y Erosión", "Variabilidad climática"]
    }
}

def seed_geografia():
    print("--- 🌍 Iniciando Expansión Granular: GEOGRAFÍA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "GEO").single().execute()
    if not sub_res.data:
        print("Error: Materia GEO no encontrada")
        return
    geo_id = sub_res.data['id']

    for week, data in GEO_CURRICULUM.items():
        topic_data = {"subject_id": geo_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - GEOGRAFIA.pdf"
        if week in [1, 2, 3]: filename = f"S{week} - GEOGRAFIA (1).pdf" # Ajuste por lista de archivos
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - GEOGRAFIA.pdf"}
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
    seed_geografia()
