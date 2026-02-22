
const { createClient } = require('@supabase/supabase-js');
require('dotenv').config({ path: '.env.local' });

const supabase = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL, process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY);

async function populateWeights() {
    console.log('--- Restaurando Pesos de Examen ---');

    const { data: areas } = await supabase.from('areas').select('*');
    const { data: subjects } = await supabase.from('subjects').select('*');

    if (!areas || !subjects) {
        console.error('No se encontraron áreas o materias.');
        return;
    }

    const weights = [];
    for (const a of areas) {
        for (const s of subjects) {
            let numQ = 2;
            if (a.name === 'Ingenierías') {
                if (s.code === 'MAT') numQ = 10;
                else if (s.code === 'RM') numQ = 12;
                else if (s.code === 'RV') numQ = 15;
                else if (s.code === 'FIS') numQ = 8;
                else if (s.code === 'QUI') numQ = 8;
                else if (s.code === 'BIO') numQ = 4;
            } else if (a.name === 'Biomédicas') {
                if (s.code === 'BIO') numQ = 12;
                else if (s.code === 'QUI') numQ = 10;
                else if (s.code === 'FIS') numQ = 6;
                else if (s.code === 'RM') numQ = 10;
                else if (s.code === 'RV') numQ = 15;
                else if (s.code === 'MAT') numQ = 8;
            } else if (a.name === 'Sociales') {
                if (s.code === 'HIS') numQ = 10;
                else if (s.code === 'GEO') numQ = 8;
                else if (s.code === 'LIT') numQ = 8;
                else if (s.code === 'LEN') numQ = 8;
                else if (s.code === 'RV') numQ = 15;
                else if (s.code === 'RM') numQ = 10;
            }

            weights.push({
                area_id: a.id,
                subject_id: s.id,
                num_preguntas: numQ,
                peso_porcentual: 0
            });
        }
    }

    const { error } = await supabase.from('area_subject_weights').upsert(weights);
    if (error) {
        console.error('Error al insertar pesos:', error);
    } else {
        console.log(`¡Éxito! Se insertaron ${weights.length} registros de pesos.`);
    }
}

populateWeights();
