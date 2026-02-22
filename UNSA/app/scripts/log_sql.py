
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv('.env.local')
url: str = os.getenv("NEXT_PUBLIC_SUPABASE_URL")
key: str = os.getenv("NEXT_PUBLIC_SUPABASE_ANON_KEY")
supabase: Client = create_client(url, key)

def setup_tables():
    print("--- 🛠️ Configurando Tablas para Expansión Granular ---")
    
    # Intentar ejecutar SQL vía RPC si está habilitado, 
    # pero como el usuario tiene acceso a la consola, 
    # lo más seguro es que yo cree las tablas mediante consultas directas a la API si es posible.
    # SIN EMBARGO, PostgREST no permite crear tablas.
    
    print("Nota: Por limitaciones de permisos, se recomienda ejecutar el siguiente SQL en el Dashboard de Supabase:")
    sql = """
    CREATE TABLE IF NOT EXISTS subtopics (
        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
        topic_id UUID REFERENCES topics(id) ON DELETE CASCADE,
        name TEXT NOT NULL,
        sort_order INTEGER DEFAULT 0,
        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
    );

    CREATE TABLE IF NOT EXISTS topic_resources (
        id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
        topic_id UUID REFERENCES topics(id) ON DELETE CASCADE,
        type TEXT CHECK (type IN ('teoria', 'practica')),
        file_path TEXT NOT NULL,
        created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
    );

    ALTER TABLE subtopics ENABLE ROW LEVEL SECURITY;
    ALTER TABLE topic_resources ENABLE ROW LEVEL SECURITY;

    CREATE POLICY "Lectura publica subtemas" ON subtopics FOR SELECT USING (true);
    CREATE POLICY "Lectura publica recursos" ON topic_resources FOR SELECT USING (true);
    CREATE POLICY "Permitir insercion subtemas" ON subtopics FOR INSERT WITH CHECK (true);
    CREATE POLICY "Permitir insercion recursos" ON topic_resources FOR INSERT WITH CHECK (true);
    """
    print(sql)

if __name__ == "__main__":
    setup_tables()
