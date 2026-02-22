
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

LIT_CURRICULUM = {
    1: {
        "name": "Teoría Literaria y Géneros",
        "subtopics": ["Conceptos: Géneros Literarios y Figuras Retóricas", "Análisis de la forma y el fondo", "Versificación y métrica básica", "Especies narrativas y líricas", "El lenguaje literario: Connotación y Estética"]
    },
    2: {
        "name": "Literatura Clásica: Grecia",
        "subtopics": ["Homer: La Ilíada (Contexto y epopeya)", "Tragedia Griega: Origen y evolución", "Sófocles: Edipo Rey (Análisis y apreciación)", "Personajes y destino en el mundo clásico", "Influencia de Grecia en Occidente"]
    },
    3: {
        "name": "Renacimiento y Barroco Universal",
        "subtopics": ["Humanismo y Renacimiento: Contexto", "Miguel de Cervantes: El Quijote de la Mancha", "Barroco: Lope de Vega y el Siglo de Oro", "William Shakespeare: Dramaturgia y Arquetipos", "Molière y el teatro neoclásico"]
    },
    4: {
        "name": "Romanticismo y Realismo Universal",
        "subtopics": ["Goethe: Los cuitas de joven Werther", "Romanticismo: Individualismo y Naturaleza", "Realismo: Balzac, Flaubert y Dostoievski", "Ernest Hemingway: El viejo y el mar", "Análisis del realismo social y psicológico"]
    },
    5: {
        "name": "Vanguardismo y Narrativa Contemporánea",
        "subtopics": ["Franz Kafka: La Metamorfosis (Deshumanización)", "Vanguardias: Surrealismo y Existencialismo", "Jorge Luis Borges: El Aleph (Ficción y Metafísica)", "Ernesto Sábato: El Túnel (Análisis psicológico)", "Innovaciones técnicas de la novela moderna"]
    },
    6: {
        "name": "Literatura Peruana: Del Prehispánico al Romanticismo",
        "subtopics": ["Literatura Quechua: Mitos y leyendas", "Crónicas: Inca Garcilaso (Comentarios Reales)", "El Barroco Colonial: Amarilis", "Mariano Melgar: El Yaraví y el patriotismo", "Costumbrismo: Segura y Pardo y Aliaga"]
    },
    7: {
        "name": "Realismo y Modernismo en el Perú",
        "subtopics": ["González Prada: Discurso en el Politeama", "Realismo post-Guerra del Pacífico", "Abraham Valdelomar: El Caballero Carmelo", "José María Eguren: Simbolismo y color", "César Vallejo: Los Heraldos Negros (Modernismo)"]
    },
    8: {
        "name": "Vanguardia e Indigenismo Peruano",
        "subtopics": ["César Vallejo: Trilce y Poemas Humanos", "Indigenismo: José María Arguedas (Los ríos profundos)", "Ciro Alegría: El mundo es ancho y ajeno", "La vanguardia andina y el Amauta", "Representación del mundo quechua y mestizo"]
    },
    9: {
        "name": "El Boom Latinoamericano en el Perú",
        "subtopics": ["Mario Vargas Llosa: Conversación en La Catedral", "La ciudad y los perros: Estructura y técnicas", "Nueva Narrativa: Julio Ramón Ribeyro (Cuentos)", "Oswaldo Reynoso: Los Inocentes", "Impacto global del Boom en la literatura peruana"]
    },
    10: {
        "name": "Literatura Regional (Arequipa)",
        "subtopics": ["Alberto Hidalgo: Ser hecho a mano (Vanguardismo)", "Edmundo de los Ríos: Los juegos verdaderos", "Mariano Melgar y la identidad mistiana", "Flora Tristán y su legado cosmopolita", "Arequipa en la literatura contemporánea"]
    }
}

def seed_literatura():
    print("--- 📚 Iniciando Expansión Granular: LITERATURA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "LIT").single().execute()
    if not sub_res.data:
        print("Error: Materia LIT no encontrada")
        return
    lit_id = sub_res.data['id']

    for week, data in LIT_CURRICULUM.items():
        topic_data = {"subject_id": lit_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - LITERATURA.pdf"
        if week in [1, 2]: filename = f"S{week} - LITERATURA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - LITERATURA.pdf"}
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
    seed_literatura()
