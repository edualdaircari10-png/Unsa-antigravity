import { NextResponse } from 'next/server';
import { callGroq } from '@/lib/groq';

export async function POST(request) {
    try {
        const { areaName, examHistory = [] } = await request.json();

        const historyText = examHistory.length > 0
            ? examHistory.map((e) => `- ${new Date(e.date).toLocaleDateString('es-PE')}: ${e.score}%`).join('\n')
            : 'Sin historial de simulacros todavía.';

        const content = await callGroq([
            {
                role: 'system',
                content: `Eres un analista educativo especializado en admisión a la UNSA 2025.
Analiza el rendimiento del estudiante y genera una predicción de ingreso.
Responde en JSON sin texto adicional ni bloques de código.`,
            },
            {
                role: 'user',
                content: `Analiza el rendimiento de un postulante al área "${areaName}" de la UNSA 2025.

Historial de simulacros:
${historyText}

Responde con este JSON:
{
  "probability": <número 0-100 representando probabilidad de ingreso>,
  "analysis": "<análisis breve en 2-3 oraciones del rendimiento y recomendaciones>",
  "suggested_topics": ["tema1 a reforzar", "tema2 a reforzar", "tema3 a reforzar"]
}`,
            },
        ], { temperature: 0.5, max_tokens: 500 });

        let parsed;
        try {
            const cleaned = content.replace(/```json?\n?/g, '').replace(/```/g, '').trim();
            parsed = JSON.parse(cleaned);
        } catch {
            parsed = { probability: 0, analysis: 'No se pudo generar la predicción.', suggested_topics: [] };
        }

        return NextResponse.json(parsed);
    } catch (error) {
        return NextResponse.json({ probability: 0, analysis: 'Error al generar predicción.', error: error.message }, { status: 500 });
    }
}
