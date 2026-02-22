import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';

export async function POST(request) {
    try {
        const { message, history = [] } = await request.json();

        const messages = [
            {
                role: 'system',
                content: `Eres un tutor experto para el examen de admisión UNSA 2025 (Universidad Nacional de San Agustín de Arequipa, Perú).
Tu rol es ayudar a los estudiantes preuniversitarios a comprender los temas del temario oficial aprobado por la Resolución N° 0220-2024.
Los ejes temáticos son: Aptitud Académica, Matemática, Ciencia y Tecnología, Ciencias Sociales y Comunicación.
Responde SIEMPRE en español, de forma clara, con ejemplos cuando sea necesario.
Si te preguntan algo fuera del temario, indica amablemente que tu especialidad es el temario UNSA 2025.
Usa formato Markdown para organizar tus respuestas.`,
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
