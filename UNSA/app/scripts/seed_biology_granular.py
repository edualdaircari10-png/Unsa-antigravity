
import os
import re
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

BIOLOGY_CURRICULUM = {
    1: {
        "name": "El origen de la vida y evolución",
        "subtopics": [
            "Concepto de la biología y sus ramas",
            "Ramas de la biología: Zoología, botánica, micología, paleontología, etc.",
            "Historia de la biología: Mundo Antiguo, Edad Media, Moderna",
            "Teorías del origen de la vida: Creacionismo, generación espontánea",
            "Teorías evolutivas: Lamarckismo, Darwinismo, Neodarwinismo",
            "Niveles de organización (Atómico hasta Ecósfera)"
        ]
    },
    2: {
        "name": "Bioquímica celular",
        "subtopics": [
            "Biomoléculas orgánicas",
            "Glúcidos: Monosacáridos, disacáridos y polisacáridos",
            "Lípidos (Composición y funciones)",
            "Proteínas y Aminoácidos",
            "Enzimas (Naturaleza y acción)",
            "Ácidos Nucleicos (ADN y replicación)"
        ]
    },
    3: {
        "name": "Célula y ciclo celular",
        "subtopics": [
            "La célula: Teoría Celular",
            "Tipos de células: Procariotas y eucariotas",
            "Estructura celular: Membrana, organelos y núcleo",
            "Ciclo celular: División y reproducción"
        ]
    },
    4: {
        "name": "Clasificación de los seres vivos e histología vegetal",
        "subtopics": [
            "Características de los seres vivos",
            "Categorías taxonómicas: Dominio hastaespecie",
            "Dominios de la vida: Archaea, Eubacteria y Eukarya",
            "Histología vegetal y Reino Plantae"
        ]
    },
    5: {
        "name": "Histología animal y Reino Animalia",
        "subtopics": [
            "Histología animal: Tejidos fundamentales",
            "Origen embrionario de los tejidos",
            "Clasificación: Epitelial, conectivo, muscular, nervioso",
            "Reino Animalia: Características y clasificación"
        ]
    },
    6: {
        "name": "Sistema digestivo y excretor",
        "subtopics": [
            "Procesos de digestión y absorción",
            "Anatomía del Sistema Digestivo",
            "Órganos del Sistema Excretor",
            "Regulación de desechos metabólicos"
        ]
    },
    7: {
        "name": "Sistema respiratorio y circulatorio",
        "subtopics": [
            "Estructura y función respiratoria en vertebrados",
            "Intercambio de gases",
            "Transporte de nutrientes y hormonas",
            "Mecánica circulatoria y Homeostasis"
        ]
    },
    8: {
        "name": "Sistema endocrino y nervioso",
        "subtopics": [
            "Glándulas y células endocrinas",
            "Hormonas y efectos biológicos",
            "Regulación corporal vía Sistema Nervioso",
            "Respuesta a estímulos"
        ]
    },
    9: {
        "name": "Sistema reproductivo e inmunitario",
        "subtopics": [
            "Reproducción en plantas y humana",
            "Modalidades: Asexual y Sexual",
            "Defensa y barreras epiteliales",
            "Inmunidad innata"
        ]
    },
    10: {
        "name": "Ecología y conservación",
        "subtopics": [
            "Ecología de poblaciones y comunidades",
            "Ecosistemas y niveles de organización",
            "Biomas terrestres y acuáticos",
            "Conservación y Desarrollo Sostenible (ODS, ANPs)"
        ]
    }
}

def seed_biology():
    print("--- 🔬 Iniciando Expansión Granular: BIOLOGÍA ---")
    
    # 1. Obtener ID de Biología
    sub_res = supabase.table("subjects").select("id").eq("code", "BIO").single().execute()
    if not sub_res.data:
        print("Error: Materia BIO no encontrada")
        return
    bio_id = sub_res.data['id']

    for week, data in BIOLOGY_CURRICULUM.items():
        # 2. Upsert Topic
        topic_data = {
            "subject_id": bio_id,
            "week_number": week,
            "name": data["name"]
        }
        topic_res = supabase.table("topics").upsert(topic_data, on_conflict="subject_id,week_number").execute()
        topic_id = topic_res.data[0]['id']
        print(f"Semana {week}: {data['name']}")

        # 3. Vincular Recursos (PDFs oficiales detectados)
        # Basado en la auditoría:
        # S1 - BIOLOGIA (1).pdf, S2 - BIOLOGIA (1).pdf, S3 - BIOLOGIA.pdf, etc.
        resources = []
        filename = f"S{week} - BIOLOGIA.pdf"
        if week in [1, 2]:
            filename = f"S{week} - BIOLOGIA (1).pdf"
        
        resources.append({"topic_id": topic_id, "type": "practica", "file_path": filename})
        
        # También el banco general si aplica (opcional para cada semana)
        # resources.append({"topic_id": topic_id, "type": "teoria", "file_path": "BANCO DE CONTENIDO DIGITAL - BIOLOGIA (1).pdf"})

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
        
        # Primero limpiar anteriores para este topic si existen (trabajo granular)
        supabase.table("subtopics").delete().eq("topic_id", topic_id).execute()
        supabase.table("subtopics").insert(sub_list).execute()
        print(f"   + {len(sub_list)} subtemas añadidos.")

if __name__ == "__main__":
    seed_biology()
