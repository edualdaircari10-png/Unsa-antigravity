
import { NextResponse } from 'next/server';
import { Groq } from 'groq-sdk';
import { createClient } from '@supabase/supabase-js';

const groq = new Groq({
    apiKey: process.env.GROQ_API_KEY,
    baseURL: 'https://api.groq.com/openai/v1'
});
const supabase = createClient(
    process.env.NEXT_PUBLIC_SUPABASE_URL,
    process.env.SUPABASE_SERVICE_ROLE_KEY || process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY
);

export async function POST(req) {
    try {
        const { subtopicId, subtopicName, topicName, subjectName } = await req.json();

        if (!subtopicId || !subtopicName) {
            return NextResponse.json({ error: 'Faltan parámetros' }, { status: 400 });
        }

        const prompt = `Actúa como un profesor experto de la Universidad Nacional de San Agustín (UNSA). 
Tu tarea es proporcionar información detallada y estructurada sobre un subtema específico del temario de ${subjectName}.

Tema general: ${topicName}
Subtema específico: ${subtopicName}

Requerimientos:
1. Usa lenguaje claro pero académico, típico de Ceprunsa.
2. Formato Markdown: usa títulos (###), listas, negritas para términos clave.
3. Incluye: Conceptos fundamentales, datos históricos relevantes (si aplica), ejemplos prácticos y una pequeña sección de "Dato UNSA" (algo que suelan preguntar sobre este tema).
4. No menciones que eres una IA.

Responde únicamente el contenido en Markdown.`;

        const chatCompletion = await groq.chat.completions.create({
            messages: [{ role: 'user', content: prompt }],
            model: 'llama-3.1-8b-instant',
        });

        const content = chatCompletion.choices[0].message.content;

        // Guardar en la base de datos
        await supabase
            .from('subtopics')
            .update({ content })
            .eq('id', subtopicId);

        return NextResponse.json({ content });
    } catch (error) {
        console.error('Error in subtopic-research:', error);
        console.error('Stack trace:', error.stack);
        console.log('Environment check:', {
            hasUrl: !!process.env.NEXT_PUBLIC_SUPABASE_URL,
            hasServiceKey: !!process.env.SUPABASE_SERVICE_ROLE_KEY,
            hasAnonKey: !!process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY,
            hasGroqKey: !!process.env.GROQ_API_KEY
        });
        return NextResponse.json({
            error: 'Error al investigar el subtema',
            details: error.message
        }, { status: 500 });
    }
}
