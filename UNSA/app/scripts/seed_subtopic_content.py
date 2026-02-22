
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

CONTENT_W1 = {
    "Concepto de la biología y sus ramas": """### Concepto e Importancia
La **Biología** (del griego *bios* = vida y *logos* = tratado o estudio) es la ciencia natural que estudia las leyes que rigen la vida en todas sus manifestaciones.

**Importancia:**
*   **Alimentación:** Mejora de cultivos y ganadería.
*   **Salud:** Desarrollo de vacunas, antibióticos y comprensión de enfermedades.
*   **Ecología:** Preservación de especies y medio ambiente.

### Ramas Principales
1.  **Zoología:** Estudio de los animales.
2.  **Botánica:** Estudio de las plantas (Teofrasto es el padre).
3.  **Micología:** Estudio de los hongos.
4.  **Microbiología:** Microorganismos (bacterias, virus).
5.  **Citología:** La célula (unidad básica).
6.  **Histología:** Tejidos.
7.  **Genética:** Herencia biológica (Mendel).
8.  **Ecología:** Relación seres vivos - ambiente.""",

    "Historia de la biología: Mundo Antiguo, Edad Media, Moderna": """### Historia de la Biología
El avance del conocimiento biológico se divide en grandes hitos:

**Mundo Antiguo:**
*   **Aristóteles:** Padre de la Biología. Clasificó animales en *Enaimos* (con sangre) y *Anaimos* (sin sangre).
*   **Teofrasto:** Padre de la Botánica.
*   **Galeno:** Pionero en anatomía y fisiología mediante disecciones.

**Edad Media:**
*   Estancamiento relativo, pero se preservaron los conocimientos griegos en el mundo árabe.

**Edad Moderna y Molecular:**
*   **Andrés Vesalio:** Padre de la Anatomía Moderna.
*   **Carlos Linneo:** Nomenclatura binomial y taxonomía.
*   **Robert Hooke:** Descubrió la célula (1665).
*   **Watson y Crick:** Estructura de la doble hélice del ADN (1953).
*   **CRISPR-Cas9:** Edición genética moderna (Emmanuelle Charpentier y Jennifer Doudna).""",

    "Teorías del origen de la vida: Creacionismo, generación espontánea": """### ¿Cómo surgió la vida?
Existen diversas posturas a lo largo de la historia:

1.  **Creacionismo:** Origen divino. Las especies son inmutables (Fijismo).
2.  **Generación Espontánea (Abiogénesis):** La vida surge de materia inerte. Defendida por Aristóteles y refutada finalmente por **Louis Pasteur** con sus matraces de cuello de cisne.
3.  **Biosperma / Panspermia (Cosmozoica):** La vida llegó a la Tierra en meteoritos (Svante Arrhenius).
4.  **Quimiosintética (Oparin-Haldane):** La más aceptada. La vida surgió por reacciones químicas en la "sopa primordial" de la Tierra primitiva. Demostrada experimentalmente por **Miller y Urey**.""",

    "Teorías evolutivas: Lamarckismo, Darwinismo, Neodarwinismo": """### Evolución: El cambio de las especies
La evolución explica cómo la vida se diversifica y adapta.

1.  **Lamarckismo (Herencia de los caracteres adquiridos):**
    *   Ley del uso y desuso: "La función crea al órgano".
    *   Los rasgos adquiridos se heredan (Ejemplo: el cuello de las jirafas). *Hoy refutada*.

2.  **Darwinismo (Selección Natural):**
    *   Publicado en "El Origen de las Especies" (1859).
    *   Sobrevive el más apto: aquel que tiene variaciones favorables para su entorno.

3.  **Neodarwinismo (Teoría Sintética):**
    *   Fusiona a Darwin con la Genética de Mendel.
    *   Explica que la evolución ocurre por **mutaciones** y **recombinación genética**, sobre las cuales actúa la selección natural.""",

    "Niveles de organización (Atómico hasta Ecósfera)": """### Jerarquía de la Vida
La materia se organiza en niveles de complejidad creciente:

**1. Nivel Químico (Abiótico):**
*   Subatómico (protones/electrones) -> Atómico -> Molecular (H2O, proteínas) -> Supramolecular (Organelos).

**2. Nivel Biológico (Biótico):**
*   **Celular:** Unidad mínima de vida.
*   **Tisular:** Conjunto de células (Tejidos).
*   **Orgánico:** Órganos (Corazón, hojas).
*   **Sistémico:** Sistemas (Digestivo).
*   **Individuo:** El ser vivo completo.

**3. Nivel Ecológico:**
*   **Población:** Conjunto de individuos de la misma especie en un lugar.
*   **Comunidad:** Diferentes especies en un área.
*   **Ecosistema:** Comunidad + medio ambiente (Biotopo + Biocenosis).
*   **Bioma / Ecósfera:** La totalidad de ecosistemas de la Tierra."""
}

def update_subtopics():
    print("--- 📚 Actualizando Contenido de Subtemas: BIOLOGÍA S1 ---")
    
    # 1. Obtener el subject_id de BIO
    sub_res = supabase.table("subjects").select("id").eq("code", "BIO").single().execute()
    bio_id = sub_res.data['id']

    # 2. Obtener el topic_id de Semana 1
    topic_res = supabase.table("topics").select("id").eq("subject_id", bio_id).eq("week_number", 1).single().execute()
    topic_id = topic_res.data['id']

    for name, content in CONTENT_W1.items():
        res = supabase.table("subtopics").update({"content": content}).eq("topic_id", topic_id).eq("name", name).execute()
        if res.data:
            print(f"✅ Actualizado: {name}")
        else:
            print(f"❌ No se encontró: {name}")

if __name__ == "__main__":
    update_subtopics()
