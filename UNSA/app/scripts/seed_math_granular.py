
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

MAT_CURRICULUM = {
    1: {
        "name": "Álgebra: Polinomios y Prod. Notables",
        "subtopics": ["Polinomios: Grado relativo y absoluto", "Polinomios especiales: Homogéneo y nulo", "Binomio al cuadrado y Leyenda", "Suma y diferencia de cubos", "Identidades algebraicas fundamentales"]
    },
    2: {
        "name": "Ecuaciones, Matrices y Sistemas",
        "subtopics": ["Ecuación Cuadrática: Discriminante y Raíces", "Propiedades: Raíces recíprocas y simétricas", "Matrices: Orden y Clases (Cuadrada, Identidad)", "Operaciones con matrices y Determinantes (Sarrus)", "Sistemas de Ecuaciones y Región de Factibilidad"]
    },
    3: {
        "name": "Funciones y Programación Lineal",
        "subtopics": ["Función Valor Absoluto: Gráfica e intersección", "Función Exponencial: Teoremas y desplazamientos", "Programación Lineal: Función objetivo", "Solución óptima y semiplanos", "Transformaciones rígidas de funciones"]
    },
    4: {
        "name": "Aritmética: Divisibilidad y Primos",
        "subtopics": ["Teoría de Divisibilidad y Multiplicidad", "Criterios de divisibilidad (2, 3, 5, 7, 9, 11, etc.)", "Principio de Arquímedes y números PESI", "Números Primos y Compuestos: Clasificación", "Estudio de los divisores de un número"]
    },
    5: {
        "name": "Fracciones e Interés Simple",
        "subtopics": ["Fracciones: Ordinarias, Decimales y Generatriz", "Conversión de decimal periódico a fracción", "Potenciación y Radicación avanzada", "Transformación de radicales", "Interés Simple: Capital y Tasa"]
    },
    6: {
        "name": "Geometría: Ángulos y Triángulos",
        "subtopics": ["Ángulos entre paralelas: Alternos y Conjugados", "Triángulos: Congruencia (ALA, LAL, LLL)", "Teoremas: Suma interna y existencia", "Líneas notables: Bisectriz, Mediatriz, Altura", "Semejanza y Relaciones métricas"]
    },
    7: {
        "name": "Polígonos y Cuadriláteros",
        "subtopics": ["Polígonos: Nomenclatura y suma de ángulos", "Cuadriláteros: Trapecios y Paralelogramos", "Poliedros Regulares: Tetraedro, Cubo, Octaedro", "Prismas y Paralelepípedos: Volumen", "Propiedades de bases medias"]
    },
    8: {
        "name": "Geometría del Espacio y Analítica",
        "subtopics": ["Analítica: Distancia entre puntos y Punto Medio", "Baricentro de un triángulo", "La Recta: Pendiente y Ecuación", "Posiciones relativas: Paralelas y Perpendiculares", "La Elipse: Ecuación y Propiedades"]
    },
    9: {
        "name": "Trigonometría I: Razones y Ángulos",
        "subtopics": ["Sistemas de Medida: Sexagesimal y Conversión", "Razones Trigonométricas en el triángulo rectángulo", "Triángulos Notables (30°, 45°, 37°/53°)", "Propiedades: Recíprocas y Complementarios", "Ángulos Verticales: Elevación y Depresión"]
    },
    10: {
        "name": "Trigonometría II: Identidades y Funciones",
        "subtopics": ["Reducción al primer cuadrante", "Identidades Pitagóricas y por Cociente", "Arcos Compuestos: Suma y diferencia", "Ángulos Múltiples: Doble y Mitad", "C.T. y Funciones: Seno y Coseno (Dominio/Rango)"]
    }
}

def seed_matematica():
    print("--- 📐 Iniciando Expansión Granular: MATEMÁTICA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "MAT").single().execute()
    if not sub_res.data:
        print("Error: Materia MAT no encontrada")
        return
    mat_id = sub_res.data['id']

    for week, data in MAT_CURRICULUM.items():
        topic_data = {"subject_id": mat_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - MATEMATICA.pdf"
        if week in [1, 2]: filename = f"S{week} - MATEMATICA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - MATEMATICA.pdf"}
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
    seed_matematica()
