
import os
import requests
from dotenv import load_dotenv

load_dotenv('.env.local')

def test_routes():
    base_url = "http://localhost:3000"
    
    # 1. Probar Investigacion (Mock)
    # Necesitamos un ID real. Tomaremos uno de la DB.
    print("--- Test: API Investigacion ---")
    payload = {
        "subtopicId": "4053b535-ee5b-4b4d-8ff7-c8915b2124b7", # ID de Geosistema
        "subtopicName": "Geosistema",
        "topicName": "Introduccion a la Geografia",
        "subjectName": "Geografia"
    }
    try:
        r = requests.post(f"{base_url}/api/ai/subtopic-research", json=payload, timeout=10)
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
            print("Investigacion OK: Content received.")
        else:
            print(f"Error: {r.text}")
    except Exception as e:
        print(f"Fetch failed: {e}")

    # 2. Probar Docs
    print("\n--- Test: API Docs ---")
    file_name = "S1 - BIOLOGIA (1).pdf"
    try:
        r = requests.get(f"{base_url}/api/docs?file={file_name}", timeout=5)
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
            print(f"Docs OK: Received {len(r.content)} bytes.")
        else:
            print(f"Error: {r.status_code}")
    except Exception as e:
        print(f"Fetch failed: {e}")

if __name__ == "__main__":
    test_routes()
