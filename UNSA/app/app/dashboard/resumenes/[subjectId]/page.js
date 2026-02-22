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
    const [subtopics, setSubtopics] = useState([]);
    const [selectedSubtopic, setSelectedSubtopic] = useState(null);
    const [resources, setResources] = useState([]);
    const [summary, setSummary] = useState('');
    const [loading, setLoading] = useState(false);
    const [loadingSummary, setLoadingSummary] = useState(false);
    const [researching, setResearching] = useState(false);
    const [showFormulario, setShowFormulario] = useState(false);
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
        if (selectedTopic) {
            loadTopicDetails(selectedTopic.id);
        }
    }, [selectedTopic]);

    const loadTopicDetails = async (topicId) => {
        setLoading(true);
        setSummary('');
        setSubtopics([]);
        setResources([]);

        // Fetch subtopics
        const { data: sub } = await supabase
            .from('subtopics')
            .select('*')
            .eq('topic_id', topicId)
            .order('sort_order');
        setSubtopics(sub || []);
        if (sub?.length > 0) setSelectedSubtopic(null); // Reset subselection when topic changes

        // Fetch resources
        const { data: res } = await supabase
            .from('topic_resources')
            .select('*')
            .eq('topic_id', topicId);
        setResources(res || []);

        // Check cache for summary (don't generate, just check)
        const { data: cached } = await supabase
            .from('ai_summaries')
            .select('content')
            .eq('topic_id', topicId)
            .is('subtopic_id', null)
            .single();

        if (cached) {
            setSummary(cached.content);
        }
        setLoading(false);
    };

    const handleResearchSubtopic = async (subtopic) => {
        setResearching(true);
        try {
            const response = await fetch('/api/ai/subtopic-research', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    subtopicId: subtopic.id,
                    subtopicName: subtopic.name,
                    topicName: selectedTopic.name,
                    subjectName: subject.name
                }),
            });

            if (!response.ok) throw new Error('Error en la API de investigación');

            const data = await response.json();
            if (data.content) {
                const updated = { ...subtopic, content: data.content };
                setSelectedSubtopic(updated);
                setSubtopics(prev => prev.map(s => s.id === subtopic.id ? updated : s));
            }
        } catch (err) {
            console.error('Error investigando subtema:', err);
            // Podrías añadir un toast aquí
        } finally {
            setResearching(false);
        }
    };

    const loadSummary = async (topicId) => {
        setLoadingSummary(true);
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
        setLoadingSummary(false);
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
                            <span className={t.week_number === 0 ? styles.temarioBadge : styles.weekBadge}>
                                {t.week_number === 0 ? '★' : `S${t.week_number}`}
                            </span>
                            {t.name}
                        </button>
                    ))}
                </div>

                {/* Summary Content */}
                <div className={styles.summaryPanel}>
                    <div className={styles.summaryHeader}>
                        <div className={styles.headerInfo}>
                            <h2>{selectedTopic?.name || 'Selecciona un tema'}</h2>
                            <p className={styles.topicMeta}>Desglose granular del temario oficial</p>
                        </div>
                        <div className={styles.headerActions}>
                            {subject?.cheat_sheet && (
                                <button
                                    className={styles.btnFormulario}
                                    onClick={() => setShowFormulario(true)}
                                >
                                    📖 Ver Formulario
                                </button>
                            )}
                            {resources.filter(r => r.type === 'practica').map((r) => (
                                <button
                                    key={r.id}
                                    className="btn btn-primary btn-sm"
                                    onClick={() => window.open(`/api/docs?file=${r.file_path}`, '_blank')}
                                >
                                    📂 Abrir Práctica
                                </button>
                            ))}
                            {selectedTopic && (
                                <button
                                    className="btn btn-secondary btn-sm"
                                    onClick={() => loadSummary(selectedTopic.id)}
                                    disabled={loadingSummary}
                                >
                                    {loadingSummary ? 'Generando...' : '✨ Solicitar Resumen IA'}
                                </button>
                            )}
                        </div>
                    </div>

                    <div className={styles.detailedContent}>
                        {loading ? (
                            <div className={styles.loadingState}>Cargando subtemas...</div>
                        ) : (
                            <div className={styles.subtopicsSection}>
                                <h3>Subtemas del temario oficial:</h3>
                                <div className={styles.subtopicGrid}>
                                    {subtopics.map(st => (
                                        <button
                                            key={st.id}
                                            className={`${styles.subtopicItem} ${selectedSubtopic?.id === st.id ? styles.subtopicItemActive : ''}`}
                                            onClick={() => setSelectedSubtopic(st)}
                                        >
                                            {st.name}
                                        </button>
                                    ))}
                                    {subtopics.length === 0 && <p className={styles.noData}>Contenido en proceso de carga...</p>}
                                </div>
                            </div>
                        )}

                        <div className={styles.interactiveArea}>
                            {selectedSubtopic ? (
                                <div className={styles.subtopicDetailView}>
                                    <div className={styles.detailHeader}>
                                        <h4>{selectedSubtopic.name}</h4>
                                        <button className={styles.closeDetail} onClick={() => setSelectedSubtopic(null)}>Cerrar detalle</button>
                                    </div>
                                    <div className={styles.detailBody}>
                                        {selectedSubtopic.content ? (
                                            <ReactMarkdown>{selectedSubtopic.content}</ReactMarkdown>
                                        ) : (
                                            <div className={styles.noContent}>
                                                {researching ? (
                                                    <div className={styles.researchingState}>
                                                        <div className={styles.spinner}></div>
                                                        <p>Investigando en profundidad con IA...</p>
                                                    </div>
                                                ) : (
                                                    <>
                                                        <p>Aún no hay contenido detallado para este subtema.</p>
                                                        <button
                                                            className="btn btn-secondary btn-sm"
                                                            onClick={() => handleResearchSubtopic(selectedSubtopic)}
                                                        >
                                                            🔍 Investigar con IA
                                                        </button>
                                                    </>
                                                )}
                                            </div>
                                        )}
                                    </div>
                                </div>
                            ) : (
                                <div className={styles.summarySection}>
                                    <hr className={styles.divider} />
                                    <div className={styles.summaryContent}>
                                        {loadingSummary ? (
                                            <div className={styles.loadingAI}>
                                                <div className={styles.spinner}></div>
                                                <span>Personalizando resumen para este tema...</span>
                                            </div>
                                        ) : summary ? (
                                            <div className={styles.markdownWrapper}>
                                                <div className={styles.summaryBadge}>Resumen Semanal Completo</div>
                                                <ReactMarkdown>{summary}</ReactMarkdown>
                                            </div>
                                        ) : (
                                            <div className={styles.summaryPlaceholder}>
                                                <p>¿Necesitas un resumen de toda la semana? Haz clic en "Solicitar Resumen IA" para procesar el contenido oficial.</p>
                                            </div>
                                        )}
                                    </div>
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            </div>

            {showFormulario && (
                <div className={styles.cheatSheetOverlay} onClick={() => setShowFormulario(false)}>
                    <div className={styles.cheatSheetContent} onClick={e => e.stopPropagation()}>
                        <div className={styles.cheatSheetHeader}>
                            <h2>Formulario de Memorización: {subject.name}</h2>
                            <button className={styles.closeOverlay} onClick={() => setShowFormulario(false)}>Cerrar</button>
                        </div>
                        <div className={styles.cheatSheetBody}>
                            <ReactMarkdown>{subject.cheat_sheet}</ReactMarkdown>
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
}
