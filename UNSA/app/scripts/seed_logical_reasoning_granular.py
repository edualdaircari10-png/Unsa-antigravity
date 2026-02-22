
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

RL_CURRICULUM = {
    1: {
        "name": "¿Qué es la Lógica? Conceptos Básicos",
        "subtopics": ["Definición y Etimología de la Lógica", "Proposición: Oraciones con valor de verdad", "Estructura de Premisa e Inferencia", "Conclusiones e Indicadores de términos", "Verdad vs Validez: Teoría correspondentista"]
    },
    2: {
        "name": "Teoría de Argumentos",
        "subtopics": ["Definición: Formal vs No formal", "Argumento Deductivo: Necesidad absoluta", "Argumento Inductivo: Probabilidad", "Argumento Abductivo: La mejor hipótesis", "Regla de implicación inversa"]
    },
    3: {
        "name": "Lógica Proposicional: Clasificación",
        "subtopics": ["Proposiciones Atómicas (Simples)", "Proposiciones Moleculares (Compuestas)", "Proposiciones Relacionales (Parentesco/Lugar)", "Autorreferenciales vs Referenciales", "Variables proposicionales (p, q, r)"]
    },
    4: {
        "name": "Operadores y Formalización",
        "subtopics": ["Operador Conjuntivo (y) y Disyuntivo (o)", "Condicional (si... entonces) y Bicondicional", "Negación, Negación Conjunta y Alterna", "Símbolos auxiliares y Jerarquía", "Reglas de Fórmulas Bien Formadas (fbf)"]
    },
    5: {
        "name": "Fórmulas y Tablas de Verdad",
        "subtopics": ["Cálculo de Tablas (2^n)", "Matriz Tautológica: Siempre verdadero", "Matriz Contradictoria: Siempre falso", "Matriz Contingente: Valores variados", "Interpretación semántica de operadores"]
    },
    6: {
        "name": "Análisis de Validez de Fórmulas",
        "subtopics": ["Método Abreviado: Procedimiento", "Asumpción de Premisas V y Conclusión F", "Reglas de verificación de contradicciones", "Demostración de invalidez", "Aplicación de reglas del método"]
    },
    7: {
        "name": "Cuadro Tradicional de Oposición",
        "subtopics": ["Proposiciones Categóricas (A, E, I, O)", "Cualidad, Cantidad y Distribución", "Relaciones: Contradictorias y Contrarias", "Relaciones: Subcontrarias y Subalternas", "Inferencia inmediata por implicación"]
    },
    8: {
        "name": "Inferencias por Equivalencia",
        "subtopics": ["Conversión: Simple y por limitación", "Obversión: Cambio de cualidad y complemento", "Contraposición: Total, parcial y limitación", "Operaciones de igualdad semántica", "Sustitución de sujeto y predicado"]
    },
    9: {
        "name": "Lógica de Clases y Diagramas",
        "subtopics": ["Variables de clase y Símbolos de pertenencia", "Clase Universal, Vacía y No vacía", "Relaciones: Inclusión, Exclusión e Igualdad", "Operaciones: Intersección, Unión y Diferencia", "Diagramas de Venn: Representación gráfica"]
    },
    10: {
        "name": "Silogismos Categóricos",
        "subtopics": ["Inferencia mediata: Tres proposiciones", "Términos P, M, S (Mayor, Medio, Menor)", "Las cuatro Figuras del silogismo", "Las ocho reglas aristotélicas de validez", "Modos válidos (Barbara, Cesare, etc.)"]
    }
}

def seed_logica():
    print("--- ⚖️ Iniciando Expansión Granular: RAZ. LÓGICO ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "RL").single().execute()
    if not sub_res.data:
        print("Error: Materia RL no encontrada")
        return
    rl_id = sub_res.data['id']

    for week, data in RL_CURRICULUM.items():
        topic_data = {"subject_id": rl_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        filename = f"S{week} - LOGICO.pdf"
        if week in [1]: filename = f"S{week} - RAZONAMIENTO LOGICO (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - LOGICO.pdf"}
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
    seed_logica()
