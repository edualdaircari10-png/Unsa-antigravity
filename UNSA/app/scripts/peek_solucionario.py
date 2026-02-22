
from pypdf import PdfReader
import os

files = [
    'c:/Users/edu/UNSA/S1 - BIOLOGIA (1).pdf',
    'c:/Users/edu/UNSA/S2 - FILOSOFIA (1).pdf',
    'c:/Users/edu/UNSA/BANCO DE CONTENIDO DIGITAL - LENGUAJE.pdf'
]

for f in files:
    if os.path.exists(f):
        print(f"\n--- {f} ---")
        reader = PdfReader(f)
        # Check last 3 pages
        num_pages = len(reader.pages)
        for i in range(max(0, num_pages - 3), num_pages):
            text = reader.pages[i].extract_text()
            if "SOLUCIONARIO" in text.upper():
                print(f"Encontrado SOLUCIONARIO en página {i+1}")
                print(text[:1000]) # Print snippet
    else:
        print(f"File not found: {f}")
