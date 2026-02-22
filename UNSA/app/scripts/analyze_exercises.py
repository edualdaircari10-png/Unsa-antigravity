
import os
from pypdf import PdfReader

PDF_FILES = [
    "c:/Users/edu/UNSA/S1 - FISICA (1).pdf",
    "c:/Users/edu/UNSA/S2 - FISICA.pdf",
    "c:/Users/edu/UNSA/S1 - MATEMATICA.pdf"
]

def analyze_pdf(path):
    print(f"\n--- Analizando: {os.path.basename(path)} ---")
    try:
        reader = PdfReader(path)
        # Extraer texto de las primeras 5 páginas para ver problemas
        text = ""
        for i in range(min(5, len(reader.pages))):
            text += f"\n--- PÁGINA {i+1} ---\n"
            text += reader.pages[i].extract_text()
        
        print(text[:2000]) # Mostrar los primeros 2000 caracteres
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    for pdf in PDF_FILES:
        if os.path.exists(pdf):
            analyze_pdf(pdf)
        else:
            print(f"No existe: {pdf}")
