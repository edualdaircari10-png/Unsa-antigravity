'use client';

import { useState, useEffect } from 'react';
import { useParams } from 'next/navigation';
import { createClient } from '@/lib/supabase/client';
import ReactMarkdown from 'react-markdown';
import { FiArrowLeft, FiRefreshCw } from 'react-icons/fi';
import Link from 'next/link';
import styles from './topic.module.css';

export default function TopicSummaryPage() {
    const { subjectId } = useParams();
    const [subject, setSubject] = useState(null);
    const [topics, setTopics] = useState([]);
    const [selectedTopic, setSelectedTopic] = useState(null);
    const [summary, setSummary] = useState('');
    const [loading, setLoading] = useState(false);
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            const { data: s } = await supabase
                .from('subjects')
                .select('*')
                .eq('id', subjectId)
                .single();
            setSubject(s);

            const { data: t } = await supabase
                .from('topics')
                .select('*')
                .eq('subject_id', subjectId)
                .order('week_number')
                .order('sort_order');
            setTopics(t || []);
            if (t?.length > 0) setSelectedTopic(t[0]);
        }
        load();
    }, [subjectId]);

    useEffect(() => {
        if (selectedTopic) loadSummary(selectedTopic.id);
    }, [selectedTopic]);

    const loadSummary = async (topicId) => {
        setLoading(true);
        setSummary('');

        // Check cache
        const { data: cached } = await supabase
            .from('ai_summaries')
            .select('content')
            .eq('topic_id', topicId)
            .is('subtopic_id', null)
            .single();

        if (cached) {
            setSummary(cached.content);
            setLoading(false);
            return;
        }

        // Generate via API
        try {
            const res = await fetch('/api/ai/summary', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ topicId, topicName: selectedTopic.name, subjectName: subject.name }),
            });
            const data = await res.json();
            setSummary(data.content || 'No se pudo generar el resumen.');
        } catch {
            setSummary('Error al generar el resumen. Intenta de nuevo.');
        }
        setLoading(false);
    };

    return (
        <div className={styles.container}>
            <Link href="/dashboard/resumenes" className={styles.backLink}>
                <FiArrowLeft size={18} /> Volver a materias
            </Link>

            <h1 className={styles.title}>{subject?.name || 'Cargando...'}</h1>

            <div className={styles.layout}>
                {/* Topic List */}
                <div className={styles.topicList}>
                    {topics.map((t) => (
                        <button
                            key={t.id}
                            className={`${styles.topicBtn} ${selectedTopic?.id === t.id ? styles.topicBtnActive : ''}`}
                            onClick={() => setSelectedTopic(t)}
                        >
                            <span className={styles.weekBadge}>S{t.week_number}</span>
                            {t.name}
                        </button>
                    ))}
                </div>

                {/* Summary Content */}
                <div className={styles.summaryPanel}>
                    <div className={styles.summaryHeader}>
                        <h2>{selectedTopic?.name || 'Selecciona un tema'}</h2>
                        {selectedTopic && (
                            <button className="btn btn-secondary btn-sm" onClick={() => loadSummary(selectedTopic.id)}>
                                <FiRefreshCw size={14} /> Regenerar
                            </button>
                        )}
                    </div>
                    <div className={styles.summaryContent}>
                        {loading ? (
                            <div className={styles.loadingAI}>
                                <div className={styles.spinner}></div>
                                <span>Generando resumen con IA...</span>
                            </div>
                        ) : summary ? (
                            <ReactMarkdown>{summary}</ReactMarkdown>
                        ) : (
                            <p className={styles.placeholder}>Selecciona un tema para ver su resumen.</p>
                        )}
                    </div>
                </div>
            </div>
        </div>
    );
}
