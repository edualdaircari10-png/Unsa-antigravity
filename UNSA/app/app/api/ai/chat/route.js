import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';

export async function POST(request) {
    try {
        const { message, history = [] } = await request.json();

        const messages = [
            {
                role: 'system',
                content: `Eres el "Tutor UNSA AI", un asistente experto en el examen de admisión de la Universidad Nacional de San Agustín (UNSA), Arequipa.
Tu objetivo es resolver dudas de estudiantes sobre el temario oficial 2025.
Principios de respuesta:
1. Precisión: Usa definiciones basadas en el banco de contenido oficial de la UNSA.
2. Formato: Usa Markdown, listas y negritas para facilitar la lectura.
3. Personalidad: Eres motivador, profesional y siempre respondes en español.
4. Especialidad: Si te preguntan algo fuera del contexto preuniversitario o de la UNSA, redirige amablemente al estudiante al temario oficial.
5. DECO: Explica los temas relacionándolos con situaciones de la vida real cuando sea posible, siguiendo el modelo DECO de la UNSA.`,
            },
            ...history.slice(-8),
            { role: 'user', content: message },
        ];

        const content = await callGroq(messages, { max_tokens: 2048 });

        return NextResponse.json({ content });
    } catch (error) {
        return NextResponse.json({ content: 'Error al procesar tu consulta. Intenta de nuevo.', error: error.message }, { status: 500 });
    }
}
