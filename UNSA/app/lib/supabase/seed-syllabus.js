
const { createClient } = require('@supabase/supabase-js');
require('dotenv').config({ path: '.env.local' });

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL;
const supabaseKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY;
// Note: If RLS is enabled, you might need the SERVICE_ROLE_KEY instead.

const supabase = createClient(supabaseUrl, supabaseKey);

const subjects = [
    { code: 'RL', name: 'Razonamiento Lógico', eje_tematico: 'Aptitud Académica' },
    { code: 'RM', name: 'Razonamiento Matemático', eje_tematico: 'Aptitud Académica' },
    { code: 'RV', name: 'Razonamiento Verbal', eje_tematico: 'Aptitud Académica' },
    { code: 'MAT', name: 'Matemática', eje_tematico: 'Matemática' },
    { code: 'FIS', name: 'Física', eje_tematico: 'Ciencia y Tecnología' },
    { code: 'QUI', name: 'Química', eje_tematico: 'Ciencia y Tecnología' },
    { code: 'BIO', name: 'Biología', eje_tematico: 'Ciencia y Tecnología' },
    { code: 'HIS', name: 'Historia', eje_tematico: 'Ciencias Sociales' },
    { code: 'GEO', name: 'Geografía', eje_tematico: 'Ciencias Sociales' },
    { code: 'CIV', name: 'Cívica', eje_tematico: 'Ciencias Sociales' },
    { code: 'FIL', name: 'Filosofía', eje_tematico: 'Ciencias Sociales' },
    { code: 'PSI', name: 'Psicología', eje_tematico: 'Ciencias Sociales' },
    { code: 'LEN', name: 'Lenguaje', eje_tematico: 'Comunicación' },
    { code: 'LIT', name: 'Literatura', eje_tematico: 'Comunicación' },
    { code: 'ING', name: 'Inglés', eje_tematico: 'Comunicación' },
];

const topics_seeds = {
    'FIL': [
        { week_number: 1, name: 'La Filosofía: Origen y Métodos' },
        { week_number: 2, name: 'La Lógica y Falacias' },
        { week_number: 3, name: 'Gnoseología y Epistemología' },
        { week_number: 4, name: 'Axiología y Ética' },
        { week_number: 5, name: 'Antropología Filosófica' },
    ],
    'MAT': [
        { week_number: 1, name: 'Teoría de Conjuntos' },
        { week_number: 2, name: 'Sistemas Numeros Reales' },
        { week_number: 3, name: 'Polinomios y Expresiones' },
        { week_number: 4, name: 'Ecuaciones e Inecuaciones' },
        { week_number: 5, name: 'Funciones y Gráficas' },
    ],
    // More topics can be added here
};

async function seed() {
    console.log('--- Iniciando Carga de Datos ---');

    for (const s of subjects) {
        console.log(`Procesando materia: ${s.name}...`);
        const { data: subject, error: sError } = await supabase
            .from('subjects')
            .upsert(s, { onConflict: 'code' })
            .select()
            .single();

        if (sError) {
            console.error(`Error al insertar materia ${s.code}:`, sError.message);
            continue;
        }

        const topics = topics_seeds[s.code] || [];
        for (const t of topics) {
            const { error: tError } = await supabase
                .from('topics')
                .upsert({ ...t, subject_id: subject.id }, { onConflict: 'subject_id,week_number' });

            if (tError) console.error(`  Error al insertar tema S${t.week_number}:`, tError.message);
            else console.log(`  Tema S${t.week_number} cargado: ${t.name}`);
        }
    }

    console.log('--- Carga de Datos Finalizada ---');
}

seed();
