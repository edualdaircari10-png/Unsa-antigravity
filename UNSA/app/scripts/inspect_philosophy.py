
import os
from pypdf import PdfReader

def inspect_pdfs():
    print("--- 🧐 Inspeccionando PDFs de Filosofía ---")
    for i in range(1, 11):
        # Intentar con S[i] - FILOSOFIA (1).pdf o S[i] - FILOSOFIA.pdf
        paths = [
            f"c:/Users/edu/UNSA/S{i} - FILOSOFIA (1).pdf",
            f"c:/Users/edu/UNSA/S{i} - FILOSOFIA.pdf"
        ]
        
        found = False
        for path in paths:
            if os.path.exists(path):
                reader = PdfReader(path)
                # Extraer texto de la primera página para ver el título y subtemas
                text = reader.pages[0].extract_text()
                print(f"SEMANA {i} ({os.path.basename(path)}):")
                # Mostrar las primeras 15 líneas para ver el índice/título
                lines = text.split('\n')[:15]
                for line in lines:
                    print(f"  {line}")
                print("-" * 30)
                found = True
                break
        
        if not found:
            print(f"SEMANA {i}: No se encontró PDF.")

if __name__ == "__main__":
    inspect_pdfs()
