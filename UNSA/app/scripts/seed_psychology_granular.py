
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

PSI_CURRICULUM = {
    1: {
        "name": "Fundamentos de la Psicología",
        "subtopics": ["Definición: Ciencia del comportamiento y procesos mentales", "Objeto: Comportamiento y Procesos Mentales", "Importancia y mejora de relaciones humanas", "Periodo Pre-científico: Dualismo y alma", "Periodo Científico: Wundt y escuelas psicológicas"]
    },
    2: {
        "name": "Mi Proyecto de Vida",
        "subtopics": ["Proyecto de vida individual: Plan y metas", "Lineamientos: Realista, Flexible y Evaluativo", "Análisis FODA: Fortalezas y Debilidades", "Análisis FODA: Oportunidades y Amenazas", "Autobiografía y rasgos de personalidad"]
    },
    3: {
        "name": "Orientación Vocacional y Tiempo",
        "subtopics": ["Proceso de orientación: Motivos e intereses", "Evaluación de aptitudes y profesión", "Gestión del tiempo: Planificación e inversión", "Estrategias: Objetivos y tiempos muertos", "Tecnología y tiempo personal"]
    },
    4: {
        "name": "Hábitos de Estudio y Técnicas",
        "subtopics": ["Hábitos: Condición física, mental y ambiental", "Técnica de Pomodoro: Ciclos y descansos", "Técnica Feynman: Cuatro pasos de comprensión", "Planificación de horarios y ruidos", "Metas por sesión y minimización de distracciones"]
    },
    5: {
        "name": "Búsqueda de Identidad",
        "subtopics": ["Autoconocimiento: Identificar debilidades y fortalezas", "Autoconcepto: Valoración cognitiva y experiencias", "Autoestima: Componentes cognitivo, afectivo y conductual", "Competencias sociales y asertividad", "Identidad personal: Rasgos únicos"]
    },
    6: {
        "name": "Sexualidad y Relaciones Humanas",
        "subtopics": ["Elección de pareja: Conocimiento y construcción", "Comportamiento sexual: Actitudes y fantasías", "Salud Sexual y Reproductiva: Bienestar y decisión", "Amistad y enamoramiento en la adolescencia", "Influencia biológica y social en la sexualidad"]
    },
    7: {
        "name": "Motivación, Afectividad e IE",
        "subtopics": ["Proceso Motivacional: Ciclo y satisfacción", "Afectividad: Estados de ánimo y subjetividad", "Emociones básicas y complejas", "Inteligencia Emocional (Goleman)", "Técnicas de Autocontrol y Respiración"]
    },
    8: {
        "name": "Resiliencia y Factores de Protección",
        "subtopics": ["Resiliencia: Adaptación en crisis", "Bienestar subjetivo y satisfacción vital", "Relación con los padres: Amor y confianza", "Tipos de familia y estilos de crianza", "Entorno social e instituciones"]
    },
    9: {
        "name": "Aprendizaje y Procesos Cognitivos",
        "subtopics": ["Teorías Cognitivas: Piaget (Estadios)", "Aprendizaje Significativo (Ausubel) y Descubrimiento (Bruner)", "Zona de Desarrollo Próximo (Vygotsky)", "Estilos de Aprendizaje de Kolb", "Metacognición y Estrategias cognitivas"]
    },
    10: {
        "name": "Personalidad y Desarrollo Humano",
        "subtopics": ["Personalidad: Temperamento (innato) y Carácter (moral)", "Las cinco dimensiones de la personalidad", "Psicología del Desarrollo: Etapa Prenatal", "Ciclo Vital: Niñez y Adolescencia", "Adultez y Vejez: Desafíos y cambios"]
    }
}

def seed_psicologia():
    print("--- 🧠 Iniciando Expansión Granular: PSICOLOGÍA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "PSI").single().execute()
    if not sub_res.data:
        print("Error: Materia PSI no encontrada")
        return
    psi_id = sub_res.data['id']

    for week, data in PSI_CURRICULUM.items():
        topic_data = {"subject_id": psi_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - PSICOLOGIA.pdf"
        if week in [1, 2]: filename = f"S{week} - PSICOLOGIA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - PSICOLOGIA.pdf"}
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
    seed_psicologia()
