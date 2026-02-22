import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';

export async function POST(request) {
  try {
    const { topicName, subjectName, count = 5, difficulty = 'medium' } = await request.json();

    const content = await callGroq([
      {
        role: 'system',
        content: `Eres un experto en elaboración de exámenes de la UNSA (Universidad Nacional de San Agustín).
Tu tarea es generar preguntas tipo admisión para el ciclo 2025.
Características obligatorias:
1. Formato DECO: Preguntas que evalúen destrezas cognitivas, no solo memoria.
2. Nivel admisión: Dificultad acorde a los exámenes ordinarios de la UNSA.
3. 5 alternativas (A-E), solo una es la correcta.
4. Explicación fundamentada para la respuesta correcta.
Responde ÚNICAMENTE en JSON válido.`,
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
