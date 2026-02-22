// Utility: call Groq API (OpenAI-compatible)
export async function callGroq(messages, options = {}) {
    const baseUrl = process.env.GROQ_BASE_URL || 'https://api.groq.com/openai/v1';
    const apiKey = process.env.GROQ_API_KEY;
    const model = process.env.GROQ_MODEL || 'llama-3.3-70b-versatile';

    const res = await fetch(`${baseUrl}/chat/completions`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${apiKey}`,
        },
        body: JSON.stringify({
            model,
            messages,
            temperature: options.temperature ?? 0.7,
            max_tokens: options.max_tokens ?? 2048,
            ...(options.response_format && { response_format: options.response_format }),
        }),
    });

    if (!res.ok) {
        const err = await res.text();
        throw new Error(`Groq API error: ${res.status} - ${err}`);
    }

    const data = await res.json();
    return data.choices[0].message.content;
}
