import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';

export async function POST(request) {
    try {
        const { topicName, subjectName, count = 5, difficulty = 'medium' } = await request.json();

        const content = await callGroq([
            {
                role: 'system',
                content: `Eres un generador de preguntas para el examen de admisión UNSA 2025 (Universidad Nacional de San Agustín de Arequipa, Perú).
Genera preguntas tipo admisión con EXACTAMENTE 5 alternativas (A, B, C, D, E), solo una correcta.
Las preguntas deben evaluar comprensión y aplicación del conocimiento (Destrezas Cognitivas DECO).
Responde SOLO con un JSON válido, sin texto adicional ni bloques de código.`,
            },
            {
                role: 'user',
                content: `Genera ${count} preguntas de dificultad ${difficulty} sobre "${topicName}" (${subjectName}).

Responde con este formato JSON exacto:
{
  "questions": [
    {
      "question_text": "texto de la pregunta",
      "options": [
        {"label": "A", "option_text": "opción A", "is_correct": false},
        {"label": "B", "option_text": "opción B", "is_correct": true},
        {"label": "C", "option_text": "opción C", "is_correct": false},
        {"label": "D", "option_text": "opción D", "is_correct": false},
        {"label": "E", "option_text": "opción E", "is_correct": false}
      ],
      "explanation": "explicación detallada de la respuesta correcta"
    }
  ]
}`,
            },
        ], { temperature: 0.8, max_tokens: 3000 });

        // Parse the JSON response
        let parsed;
        try {
            const cleaned = content.replace(/```json?\n?/g, '').replace(/```/g, '').trim();
            parsed = JSON.parse(cleaned);
        } catch {
            parsed = { questions: [] };
        }

        return NextResponse.json(parsed);
    } catch (error) {
        return NextResponse.json({ error: error.message, questions: [] }, { status: 500 });
    }
}
