import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';
import { createClient } from '@/lib/supabase/server';

export async function POST(request) {
    try {
        const { topicId, topicName, subjectName } = await request.json();

        const content = await callGroq([
            {
                role: 'system',
                content: `Eres un profesor experto de la Universidad Nacional de San Agustín (UNSA), especializado en el examen de admisión 2025. 
Genera resúmenes educativos COMPLETOS y DETALLADOS en español, siguiendo el temario oficial.
Usa formato Markdown con títulos, listas, negritas y tablas. Enfócate en conceptos clave y datos que suelen preguntar en los exámenes de la UNSA (enfoque DECO).`,
            },
            {
                role: 'user',
                content: `Genera un resumen detallado y estructurado del tema "${topicName}" de la materia "${subjectName}" para el examen UNSA 2025.
Incluye:
1. Definición y conceptos fundamentales.
2. Puntos clave y "Palabras clave" del tema.
3. Ejemplos prácticos o casos de aplicación.
4. "Tip de Admisión": Un dato específico que suele venir en el examen sobre este tema.`,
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
