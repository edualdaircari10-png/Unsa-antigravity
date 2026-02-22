
-- 1. ÁREAS (Ingenierías, Biomédicas, Sociales)
INSERT INTO areas (name) VALUES ('Ingenierías'), ('Biomédicas'), ('Sociales') 
ON CONFLICT (name) DO NOTHING;

-- 2. MATERIAS (15 materias oficiales)
INSERT INTO subjects (code, name, eje_tematico) VALUES
('RL', 'Razonamiento Lógico', 'Aptitud Académica'),
('RM', 'Razonamiento Matemático', 'Aptitud Académica'),
('RV', 'Razonamiento Verbal', 'Aptitud Académica'),
('MAT', 'Matemática', 'Matemática'),
('FIS', 'Física', 'Ciencia y Tecnología'),
('QUI', 'Química', 'Ciencia y Tecnología'),
('BIO', 'Biología', 'Ciencia y Tecnología'),
('HIS', 'Historia', 'Ciencias Sociales'),
('GEO', 'Geografía', 'Ciencias Sociales'),
('CIV', 'Cívica', 'Ciencias Sociales'),
('FIL', 'Filosofía', 'Ciencias Sociales'),
('PSI', 'Psicología', 'Ciencias Sociales'),
('LEN', 'Lenguaje', 'Comunicación'),
('LIT', 'Literatura', 'Comunicación'),
('ING', 'Inglés', 'Comunicación')
ON CONFLICT (code) DO UPDATE SET name = EXCLUDED.name, eje_tematico = EXCLUDED.eje_tematico;

-- 3. PESOS DE SIMULACRO (Crucial para el Dashboard)
-- Limpiamos primero para asegurar que el cross join funcione sin basura
TRUNCATE TABLE area_subject_weights;
INSERT INTO area_subject_weights (area_id, subject_id, num_preguntas, peso_porcentual)
SELECT a.id, s.id, 
  CASE 
    WHEN a.name = 'Ingenierías' THEN 
      CASE 
        WHEN s.code = 'MAT' THEN 10 WHEN s.code = 'RM' THEN 12 WHEN s.code = 'RV' THEN 15 
        WHEN s.code = 'FIS' THEN 8 WHEN s.code = 'QUI' THEN 8 WHEN s.code = 'BIO' THEN 4
        WHEN s.code = 'HIS' THEN 4 WHEN s.code = 'GEO' THEN 4 WHEN s.code = 'RL' THEN 4
        ELSE 2 
      END
    WHEN a.name = 'Biomédicas' THEN 
      CASE 
        WHEN s.code = 'BIO' THEN 12 WHEN s.code = 'QUI' THEN 10 WHEN s.code = 'FIS' THEN 6
        WHEN s.code = 'RM' THEN 10 WHEN s.code = 'RV' THEN 15 WHEN s.code = 'MAT' THEN 8
        WHEN s.code = 'LEN' THEN 4 WHEN s.code = 'HIS' THEN 3
        ELSE 2 
      END
    WHEN a.name = 'Sociales' THEN 
      CASE 
        WHEN s.code = 'HIS' THEN 10 WHEN s.code = 'GEO' THEN 8 WHEN s.code = 'LIT' THEN 8
        WHEN s.code = 'LEN' THEN 8 WHEN s.code = 'RV' THEN 15 WHEN s.code = 'RM' THEN 10
        WHEN s.code = 'CIV' THEN 6 WHEN s.code = 'MAT' THEN 4
        ELSE 3 
      END
  END as num_q,
  0
FROM areas a CROSS JOIN subjects s;

-- 4. TEMAS (10 Semanas para FIL, MAT, BIO como ejemplo base)
DO $$ 
DECLARE sub_id UUID;
BEGIN
    -- FILOSOFÍA
    SELECT id INTO sub_id FROM subjects WHERE code = 'FIL';
    INSERT INTO topics (subject_id, week_number, name) VALUES
    (sub_id, 1, 'La Filosofía: Origen y Métodos'), (sub_id, 2, 'La Lógica y Falacias'), (sub_id, 3, 'Gnoseología'), 
    (sub_id, 4, 'Epistemología'), (sub_id, 5, 'Filosofía Política'), (sub_id, 6, 'Axiología'),
    (sub_id, 7, 'Ética'), (sub_id, 8, 'Dilemas Morales'), (sub_id, 9, 'Estética'), (sub_id, 10, 'Filosofía en el Perú')
    ON CONFLICT DO NOTHING;

    -- MATEMÁTICA
    SELECT id INTO sub_id FROM subjects WHERE code = 'MAT';
    INSERT INTO topics (subject_id, week_number, name) VALUES
    (sub_id, 1, 'Lógica y Conjuntos'), (sub_id, 2, 'Números Reales'), (sub_id, 3, 'Polinomios'), 
    (sub_id, 4, 'Ecuaciones'), (sub_id, 5, 'Funciones'), (sub_id, 6, 'Geometría'),
    (sub_id, 7, 'Geometría Analítica'), (sub_id, 8, 'Logaritmos'), (sub_id, 9, 'Trigonometría'), (sub_id, 10, 'Límites')
    ON CONFLICT DO NOTHING;

    -- BIOLOGÍA
    SELECT id INTO sub_id FROM subjects WHERE code = 'BIO';
    INSERT INTO topics (subject_id, week_number, name) VALUES
    (sub_id, 1, 'La Célula'), (sub_id, 2, 'Bioenergética'), (sub_id, 3, 'Sistema Nervioso'), 
    (sub_id, 4, 'Coordinación Humana'), (sub_id, 5, 'Reproducción'), (sub_id, 6, 'Genética'),
    (sub_id, 7, 'Evolución'), (sub_id, 8, 'Ecología'), (sub_id, 9, 'Biotecnología'), (sub_id, 10, 'Salud')
    ON CONFLICT DO NOTHING;
END $$;
