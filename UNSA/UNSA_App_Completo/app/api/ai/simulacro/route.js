import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';

export async function POST(request) {
    try {
        const { areaName, weights } = await request.json();

        const subjectList = weights.map((w) => `- ${w.subjectName} (${w.subjectCode}): ${w.numPreguntas} preguntas`).join('\n');

        const content = await callGroq([
            {
                role: 'system',
                content: `Eres un generador de exámenes simulacro para la admisión UNSA 2025.
Genera preguntas tipo admisión con 5 alternativas (A-E), solo una correcta.
Responde SOLO con JSON válido, sin texto adicional ni bloques de código.`,
            },
            {
                role: 'user',
                content: `Genera un examen simulacro para el área "${areaName}" con la siguiente distribución EXACTA de preguntas por materia:

${subjectList}

Total: 80 preguntas.

Responde en JSON con este formato:
{
  "questions": [
    {
      "question_text": "...",
      "subject": "nombre de la materia",
      "options": [
        {"label": "A", "option_text": "...", "is_correct": false},
        {"label": "B", "option_text": "...", "is_correct": true},
        {"label": "C", "option_text": "...", "is_correct": false},
        {"label": "D", "option_text": "...", "is_correct": false},
        {"label": "E", "option_text": "...", "is_correct": false}
      ],
      "explanation": "..."
    }
  ]
}

IMPORTANTE: Genera EXACTAMENTE el número de preguntas indicado para cada materia. Las preguntas deben ser de nivel admisión universitaria.`,
            },
        ], { temperature: 0.8, max_tokens: 16000 });

        let parsed;
        try {
            const cleaned = content.replace(/```json?\n?/g, '').replace(/```/g, '').trim();
            parsed = JSON.parse(cleaned);
        } catch {
            // Try to extract partial JSON
            try {
                const match = content.match(/\{[\s\S]*"questions"[\s\S]*\}/);
                if (match) parsed = JSON.parse(match[0]);
                else parsed = { questions: [] };
            } catch {
                parsed = { questions: [] };
            }
        }

        return NextResponse.json(parsed);
    } catch (error) {
        return NextResponse.json({ error: error.message, questions: [] }, { status: 500 });
    }
}
