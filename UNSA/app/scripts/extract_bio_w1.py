
from pypdf import PdfReader
import re
import json

def extract_content(file_path):
    reader = PdfReader(file_path)
    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + "\n"
    
    # Intentar segmentar por temas comunes que el usuario detalló
    sections = {
        "ramas": "",
        "historia": "",
        "origen_vida": "",
        "evolucion": "",
        "niveles": ""
    }
    
    # Búsqueda ruda por palabras clave
    sections["ramas"] = re.search(r"(CONCEPTO.*?)(?=HISTORIA|ANTECEDENTES|TEORÍAS|$)", full_text, re.S | re.I)
    sections["historia"] = re.search(r"(HISTORIA.*?)(?=TEORÍAS|ORIGEN|$)", full_text, re.S | re.I)
    sections["origen_vida"] = re.search(r"(TEORÍAS DEL ORIGEN.*?)(?=TEORÍAS EVOLUTIVAS|EVOLUCIÓN|$)", full_text, re.S | re.I)
    sections["evolucion"] = re.search(r"(TEORÍAS EVOLUTIVAS.*?)(?=NIVELES|SERES VIVOS|$)", full_text, re.S | re.I)
    sections["niveles"] = re.search(r"(NIVELES DE ORGANIZACIÓN.*?)(?=BIBLIOGRAFÍA|SOLUCIONARIO|$)", full_text, re.S | re.I)
    
    results = {}
    for k, v in sections.items():
        results[k] = v.group(1).strip() if v else "No se detectó sección clara en este PDF."

    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    extract_content("c:/Users/edu/UNSA/S1 - BIOLOGIA (1).pdf")
