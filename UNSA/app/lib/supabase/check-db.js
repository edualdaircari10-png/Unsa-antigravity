
const { createClient } = require('@supabase/supabase-js');
require('dotenv').config({ path: '.env.local' });

const supabase = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL, process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY);

async function check() {
    console.log('--- Diagnóstico de Base de Datos ---');

    const { count: subjectsCount } = await supabase.from('subjects').select('*', { count: 'exact', head: true });
    console.log(`Materias (subjects): ${subjectsCount || 0}`);

    const { count: topicsCount } = await supabase.from('topics').select('*', { count: 'exact', head: true });
    console.log(`Temas (topics): ${topicsCount || 0}`);

    const { count: areasCount } = await supabase.from('areas').select('*', { count: 'exact', head: true });
    console.log(`Áreas (areas): ${areasCount || 0}`);

    const { data: weights } = await supabase.from('area_subject_weights').select('id').limit(5);
    console.log(`Pesos (area_subject_weights): ${weights?.length || 0}`);

    if (!subjectsCount) {
        console.log('\n¡ADVERTENCIA!: No hay materias en la base de datos.');
    }
}

check();
