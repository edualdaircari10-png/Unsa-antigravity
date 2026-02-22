'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import { SUBJECT_ICONS } from '@/lib/constants';
import { FiEdit3, FiChevronRight, FiPlay } from 'react-icons/fi';
import toast from 'react-hot-toast';
import styles from './ejercicios.module.css';

export default function EjerciciosPage() {
    const [subjects, setSubjects] = useState([]);
    const [selectedSubject, setSelectedSubject] = useState(null);
    const [topics, setTopics] = useState([]);
    const [questions, setQuestions] = useState([]);
    const [currentQ, setCurrentQ] = useState(0);
    const [selectedAnswer, setSelectedAnswer] = useState(null);
    const [answered, setAnswered] = useState(false);
    const [feedback, setFeedback] = useState('');
    const [score, setScore] = useState({ correct: 0, total: 0 });
    const [generating, setGenerating] = useState(false);
    const [selectedTopic, setSelectedTopic] = useState(null);
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            const { data } = await supabase.from('subjects').select('*').order('eje_tematico').order('name');
            setSubjects(data || []);
        }
        load();
    }, []);

    const selectSubject = async (s) => {
        setSelectedSubject(s);
        const { data: t } = await supabase.from('topics').select('*').eq('subject_id', s.id).order('week_number');
        setTopics(t || []);
        setQuestions([]);
        setCurrentQ(0);
        setScore({ correct: 0, total: 0 });
    };

    const startPractice = async (topic) => {
        setSelectedTopic(topic);
        setGenerating(true);
        setQuestions([]);
        setCurrentQ(0);
        setScore({ correct: 0, total: 0 });
        setSelectedAnswer(null);
        setAnswered(false);
        setFeedback('');

        try {
            const res = await fetch('/api/ai/questions', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    topicName: topic.name,
                    subjectName: selectedSubject.name,
                    count: 5,
                    difficulty: 'medium',
                }),
            });
            const data = await res.json();
            if (data.questions?.length > 0) {
                setQuestions(data.questions);
            } else {
                toast.error('No se pudieron generar preguntas');
            }
        } catch {
            toast.error('Error al generar preguntas');
        }
        setGenerating(false);
    };

    const handleAnswer = async (label) => {
        if (answered) return;
        setSelectedAnswer(label);
        setAnswered(true);

        const q = questions[currentQ];
        const correct = q.options.find((o) => o.is_correct)?.label;
        const isCorrect = label === correct;

        setScore((p) => ({ correct: p.correct + (isCorrect ? 1 : 0), total: p.total + 1 }));

        if (isCorrect) {
            setFeedback('✅ ¡Correcto!');
        } else {
            setFeedback(`❌ Incorrecto. La respuesta correcta es **${correct}**.\n\n${q.explanation || ''}`);
        }

        // Save answer
        const { data: { user } } = await supabase.auth.getUser();
        if (user) {
            await supabase.from('user_answers').insert({
                user_id: user.id,
                question_id: q.id || null,
                selected_option: label,
                is_correct: isCorrect,
            });
        }
    };

    const nextQuestion = () => {
        setSelectedAnswer(null);
        setAnswered(false);
        setFeedback('');
        setCurrentQ((p) => p + 1);
    };

    // View: subject list
    if (!selectedSubject) {
        return (
            <div className={styles.container}>
                <div className={styles.header}>
                    <h1><FiEdit3 size={28} /> Ejercicios Interactivos</h1>
                    <p>Selecciona una materia para practicar con 5 alternativas y retroalimentación IA</p>
                </div>
                <div className={styles.subjectGrid}>
                    {subjects.map((s) => (
                        <button key={s.id} className={styles.subjectCard} onClick={() => selectSubject(s)}>
                            <span className={styles.subjectIcon}>{SUBJECT_ICONS[s.code] || '📘'}</span>
                            <span className={styles.subjectName}>{s.name}</span>
                            <span className={styles.ejeName}>{s.eje_tematico}</span>
                        </button>
                    ))}
                </div>
            </div>
        );
    }

    // View: topic list
    if (questions.length === 0 && !generating) {
        return (
            <div className={styles.container}>
                <button className={styles.backBtn} onClick={() => setSelectedSubject(null)}>← Volver a materias</button>
                <h1 className={styles.title}>{SUBJECT_ICONS[selectedSubject.code]} {selectedSubject.name}</h1>
                <p className={styles.subtitle}>Selecciona un tema para generar preguntas</p>
                <div className={styles.topicList}>
                    {topics.map((t) => (
                        <button key={t.id} className={styles.topicCard} onClick={() => startPractice(t)}>
                            <span className={styles.weekTag}>S{t.week_number}</span>
                            <span>{t.name}</span>
                            <FiPlay size={16} className={styles.playIcon} />
                        </button>
                    ))}
                </div>
            </div>
        );
    }

    // View: generating
    if (generating) {
        return (
            <div className={styles.container}>
                <div className={styles.loadingCenter}>
                    <div className={styles.spinner}></div>
                    <p>Generando preguntas con IA...</p>
                </div>
            </div>
        );
    }

    // View: quiz complete
    if (currentQ >= questions.length) {
        return (
            <div className={styles.container}>
                <div className={styles.resultCard}>
                    <h2>🎯 Práctica Completada</h2>
                    <div className={styles.resultScore}>
                        <span className={styles.resultNumber}>{score.correct}/{score.total}</span>
                        <span className={styles.resultLabel}>respuestas correctas</span>
                    </div>
                    <div className={styles.resultPercent}>
                        {Math.round((score.correct / score.total) * 100)}%
                    </div>
                    <div className={styles.resultActions}>
                        <button className="btn btn-primary" onClick={() => startPractice(selectedTopic)}>Repetir tema</button>
                        <button className="btn btn-secondary" onClick={() => { setQuestions([]); setCurrentQ(0); }}>Otro tema</button>
                    </div>
                </div>
            </div>
        );
    }

    // View: question
    const q = questions[currentQ];

    return (
        <div className={styles.container}>
            <div className={styles.quizHeader}>
                <span>Pregunta {currentQ + 1} de {questions.length}</span>
                <span className={styles.scoreTag}>✅ {score.correct}/{score.total}</span>
            </div>

            <div className={styles.questionCard}>
                <p className={styles.questionText}>{q.question_text}</p>

                <div className={styles.optionsList}>
                    {q.options.map((o) => {
                        let cls = styles.optionBtn;
                        if (answered) {
                            if (o.is_correct) cls += ` ${styles.optionCorrect}`;
                            else if (o.label === selectedAnswer && !o.is_correct) cls += ` ${styles.optionWrong}`;
                        } else if (o.label === selectedAnswer) {
                            cls += ` ${styles.optionSelected}`;
                        }
                        return (
                            <button key={o.label} className={cls} onClick={() => handleAnswer(o.label)} disabled={answered}>
                                <span className={styles.optionLabel}>{o.label}</span>
                                <span>{o.option_text}</span>
                            </button>
                        );
                    })}
                </div>

                {answered && (
                    <div className={styles.feedbackBox}>
                        <p>{feedback}</p>
                        {currentQ < questions.length - 1 ? (
                            <button className="btn btn-primary btn-sm" onClick={nextQuestion}>Siguiente →</button>
                        ) : (
                            <button className="btn btn-success btn-sm" onClick={nextQuestion}>Ver resultados</button>
                        )}
                    </div>
                )}
            </div>
        </div>
    );
}
