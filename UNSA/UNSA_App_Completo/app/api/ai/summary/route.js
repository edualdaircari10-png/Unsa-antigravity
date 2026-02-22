import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';
import { createClient } from '@/lib/supabase/server';

export async function POST(request) {
    try {
        const { topicId, topicName, subjectName } = await request.json();

        const content = await callGroq([
            {
                role: 'system',
                content: `Eres un profesor experto preparando estudiantes para el examen de admisión UNSA 2025 (Universidad Nacional de San Agustín de Arequipa, Perú). 
Genera resúmenes educativos COMPLETOS y DETALLADOS en español.
Incluye: definiciones claras, fórmulas cuando aplique, ejemplos prácticos, datos clave y esquemas conceptuales.
Usa formato Markdown con títulos, listas, negritas y tablas cuando sea útil.
El objetivo es que el estudiante comprenda el tema para responder preguntas tipo admisión.`,
            },
            {
                role: 'user',
                content: `Genera un resumen completo y detallado del tema "${topicName}" de la materia "${subjectName}" para el examen de admisión UNSA 2025. 
Incluye:
1. Definición y conceptos fundamentales
2. Fórmulas o reglas principales (si aplica)
3. Ejemplos resueltos paso a paso
4. Datos clave que suelen preguntar en exámenes
5. Tips para recordar`,
            },
        ], { max_tokens: 3000 });

        // Cache the summary
        if (topicId) {
            const supabase = await createClient();
            await supabase.from('ai_summaries').upsert({
                topic_id: topicId,
                subtopic_id: null,
                content,
                format: 'markdown',
                generated_at: new Date().toISOString(),
            }, { onConflict: 'topic_id,subtopic_id' });
        }

        return NextResponse.json({ content });
    } catch (error) {
        return NextResponse.json({ error: error.message }, { status: 500 });
    }
}
