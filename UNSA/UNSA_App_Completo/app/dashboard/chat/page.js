'use client';

import { useState, useEffect, useRef } from 'react';
import { createClient } from '@/lib/supabase/client';
import { FiMessageCircle, FiSend, FiTrash2 } from 'react-icons/fi';
import ReactMarkdown from 'react-markdown';
import styles from './chat.module.css';

export default function ChatPage() {
    const [messages, setMessages] = useState([]);
    const [input, setInput] = useState('');
    const [loading, setLoading] = useState(false);
    const messagesEndRef = useRef(null);
    const supabase = createClient();

    useEffect(() => {
        loadHistory();
    }, []);

    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
    }, [messages]);

    const loadHistory = async () => {
        const { data: { user } } = await supabase.auth.getUser();
        if (!user) return;
        const { data } = await supabase
            .from('chat_history')
            .select('*')
            .eq('user_id', user.id)
            .order('created_at', { ascending: true })
            .limit(50);
        setMessages(data || []);
    };

    const sendMessage = async () => {
        if (!input.trim() || loading) return;
        const userMsg = input.trim();
        setInput('');
        setLoading(true);

        const newUserMsg = { role: 'user', content: userMsg, created_at: new Date().toISOString() };
        setMessages((prev) => [...prev, newUserMsg]);

        // Save user message
        const { data: { user } } = await supabase.auth.getUser();
        if (user) {
            await supabase.from('chat_history').insert({ user_id: user.id, role: 'user', content: userMsg });
        }

        // Get AI response
        try {
            const res = await fetch('/api/ai/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: userMsg,
                    history: messages.slice(-10).map((m) => ({ role: m.role, content: m.content })),
                }),
            });
            const data = await res.json();
            const aiMsg = { role: 'assistant', content: data.content || 'No pude generar una respuesta.', created_at: new Date().toISOString() };
            setMessages((prev) => [...prev, aiMsg]);

            if (user) {
                await supabase.from('chat_history').insert({ user_id: user.id, role: 'assistant', content: aiMsg.content });
            }
        } catch {
            setMessages((prev) => [...prev, { role: 'assistant', content: 'Error de conexión. Intenta de nuevo.', created_at: new Date().toISOString() }]);
        }
        setLoading(false);
    };

    const clearChat = async () => {
        const { data: { user } } = await supabase.auth.getUser();
        if (user) {
            await supabase.from('chat_history').delete().eq('user_id', user.id);
        }
        setMessages([]);
    };

    const handleKeyDown = (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    };

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <div>
                    <h1><FiMessageCircle size={24} /> Tutor IA</h1>
                    <p>Pregunta sobre cualquier tema del temario UNSA 2025</p>
                </div>
                <button className="btn btn-secondary btn-sm" onClick={clearChat}>
                    <FiTrash2 size={14} /> Limpiar
                </button>
            </div>

            <div className={styles.chatArea}>
                {messages.length === 0 && (
                    <div className={styles.emptyState}>
                        <span className={styles.emptyIcon}>🎓</span>
                        <h3>¡Hola! Soy tu tutor IA</h3>
                        <p>Puedo ayudarte con cualquier tema del temario de admisión UNSA 2025. Pregúntame sobre:</p>
                        <div className={styles.suggestions}>
                            {['Lógica Proposicional', 'Leyes de Newton', 'Historia de la República', 'Funciones Exponenciales', 'Silogismos Categóricos'].map((s, i) => (
                                <button key={i} className={styles.suggestionBtn} onClick={() => { setInput(`Explícame "${s}"`); }}>
                                    {s}
                                </button>
                            ))}
                        </div>
                    </div>
                )}

                {messages.map((m, i) => (
                    <div key={i} className={`${styles.message} ${m.role === 'user' ? styles.messageUser : styles.messageAI}`}>
                        <div className={styles.messageBubble}>
                            {m.role === 'assistant' ? <ReactMarkdown>{m.content}</ReactMarkdown> : m.content}
                        </div>
                    </div>
                ))}

                {loading && (
                    <div className={`${styles.message} ${styles.messageAI}`}>
                        <div className={styles.messageBubble}>
                            <div className={styles.typing}>
                                <span></span><span></span><span></span>
                            </div>
                        </div>
                    </div>
                )}
                <div ref={messagesEndRef} />
            </div>

            <div className={styles.inputArea}>
                <textarea
                    className={styles.chatInput}
                    value={input}
                    onChange={(e) => setInput(e.target.value)}
                    onKeyDown={handleKeyDown}
                    placeholder="Escribe tu pregunta..."
                    rows={1}
                    disabled={loading}
                />
                <button className={styles.sendBtn} onClick={sendMessage} disabled={!input.trim() || loading}>
                    <FiSend size={20} />
                </button>
            </div>
        </div>
    );
}
