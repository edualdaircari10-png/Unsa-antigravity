
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

CIV_CURRICULUM = {
    1: {
        "name": "Derechos Humanos: Conceptos y Dignidad",
        "subtopics": ["Persona: Etimología y definición", "Dignidad Humana: Naturaleza y valor", "Derecho: Etimología y normas de convivencia", "Definición de Derechos Humanos", "Características de los DDHH"]
    },
    2: {
        "name": "Tipología y Protección Internacional",
        "subtopics": ["Primera Generación: Derechos civiles y políticos", "Segunda Generación: Económicos y sociales", "Tercera Generación: Solidaridad y colectivos", "DIDH: Deberes de los Estados", "Declaración Universal de los DDHH (DUDH)"]
    },
    3: {
        "name": "Pactos y Sistema Interamericano",
        "subtopics": ["PIDCP: Derechos Civiles y Políticos", "PIDESC: Salud, educación y vivienda", "Convención sobre los Derechos del Niño", "Sistema Interamericano: Pacto de San José", "CIDH y Corte IDH"]
    },
    4: {
        "name": "Protección Nacional y Ciudadanía",
        "subtopics": ["Rol del Estado en democracia", "Constitución de 1993: Partes y Estructura", "Derechos Fundamentales (Art. 2)", "Ciudadanía: Concepto y pertenencia", "Suspensión de la Ciudadanía (Interdicción/Pena)"]
    },
    5: {
        "name": "Participación y Mecanismos Ciudadanos",
        "subtopics": ["Definición y niveles de Participación", "Mecanismos de Participación: Referéndum e iniciativas", "Mecanismos de Control: Revocatoria y remoción", "Demanda de rendición de cuentas", "Perfil del buen ciudadano"]
    },
    6: {
        "name": "Convivencia y Resolución de Conflictos",
        "subtopics": ["Convivencia Democrática: Valores y práctica", "Desafíos: Delincuencia, discriminación y violencia", "El Conflicto: Incompatibilidad e intereses", "Negociación y Mediación", "MARC'S: Conciliación y Arbitraje"]
    },
    7: {
        "name": "Estado de Derecho y Seguridad",
        "subtopics": ["Definición y Pilares del Estado de Derecho", "Atentados: Corrupción y abuso de poder", "Policía Nacional del Perú (PNP): Funciones", "Regímenes de Excepción: Estado de Emergencia", "Estado de Sitio"]
    },
    8: {
        "name": "Identidad Cultural e Interculturalidad",
        "subtopics": ["Cultura: Rasgos y rasgos distintivos", "Interculturalidad en la gestión pública", "Identidad Nacional: Símbolos y patriotismo", "Héroes nacionales y acción heroica", "Chauvinismo y Regionalismo"]
    },
    9: {
        "name": "Patrimonio de la Nación I",
        "subtopics": ["Patrimonio: Bienes e identidad", "Patrimonio Natural: Reservas y biomas", "Patrimonio Cultural Material: Mueble e Inmueble", "Sitios arqueológicos e históricos", "Patrimonio Subacuático e Industrial"]
    },
    10: {
        "name": "Patrimonio de la Nación II y UNESCO",
        "subtopics": ["Patrimonio Inmaterial: Folclore y gastronomía", "Amenazas: Vandalismo y Huaqueo", "Salvaguarda y Protección", "Patrimonio Mundial (UNESCO)", "Documentación y conservación"]
    }
}

def seed_civica():
    print("--- 🏛️ Iniciando Expansión Granular: CÍVICA ---")
    
    sub_res = supabase.table("subjects").select("id").eq("code", "CIV").single().execute()
    if not sub_res.data:
        print("Error: Materia CIV no encontrada")
        return
    civ_id = sub_res.data['id']

    for week, data in CIV_CURRICULUM.items():
        topic_data = {"subject_id": civ_id, "week_number": week, "name": data["name"]}
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        # Recursos
        filename = f"S{week} - CIVICA.pdf"
        if week in [1, 2]: filename = f"S{week} - CIVICA (1).pdf"
        
        resources = [
            {"topic_id": topic_id, "type": "practica", "file_path": filename},
            {"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - CIVICA.pdf"}
        ]
        try: supabase.table("topic_resources").upsert(resources).execute()
        except: pass

        # Subtopics
        sub_list = [{"topic_id": topic_id, "name": name, "sort_order": i+1} for i, name in enumerate(data["subtopics"])]
        try:
            supabase.table("subtopics").delete().eq("topic_id", topic_id).execute()
            supabase.table("subtopics").insert(sub_list).execute()
            print(f"   + {len(sub_list)} subtemas.")
        except Exception as e: print(f"   ! Error: {e}")

if __name__ == "__main__":
    seed_civica()
