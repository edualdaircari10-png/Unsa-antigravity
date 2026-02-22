'use client';

import { useState, useEffect, useRef } from 'react';
import { useRouter } from 'next/navigation';
import { createClient } from '@/lib/supabase/client';
import { FiClock, FiFileText, FiPlay, FiAlertTriangle } from 'react-icons/fi';
import toast from 'react-hot-toast';
import styles from './simulacro.module.css';

export default function SimulacroPage() {
    const [profile, setProfile] = useState(null);
    const [weights, setWeights] = useState([]);
    const [activeExam, setActiveExam] = useState(null);
    const [questions, setQuestions] = useState([]);
    const [currentQ, setCurrentQ] = useState(0);
    const [answers, setAnswers] = useState({});
    const [timeLeft, setTimeLeft] = useState(150 * 60); // 2h30m in seconds
    const [examStarted, setExamStarted] = useState(false);
    const [generating, setGenerating] = useState(false);
    const [finished, setFinished] = useState(false);
    const [results, setResults] = useState(null);
    const timerRef = useRef(null);
    const router = useRouter();
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            const { data: { user } } = await supabase.auth.getUser();
            if (!user) return;
            const { data: p } = await supabase.from('profiles').select('*, areas(id, name)').eq('id', user.id).single();
            setProfile(p);
            if (p?.area_id) {
                const { data: w } = await supabase.from('area_subject_weights').select('*, subjects(name, code)').eq('area_id', p.area_id).order('num_preguntas', { ascending: false });
                setWeights(w || []);
            }
        }
        load();
        return () => { if (timerRef.current) clearInterval(timerRef.current); };
    }, []);

    // Timer
    useEffect(() => {
        if (examStarted && !finished) {
            timerRef.current = setInterval(() => {
                setTimeLeft((prev) => {
                    if (prev <= 1) { finishExam(); return 0; }
                    return prev - 1;
                });
            }, 1000);
        }
        return () => { if (timerRef.current) clearInterval(timerRef.current); };
    }, [examStarted, finished]);

    const formatTime = (s) => {
        const h = Math.floor(s / 3600);
        const m = Math.floor((s % 3600) / 60);
        const sec = s % 60;
        return `${h}:${String(m).padStart(2, '0')}:${String(sec).padStart(2, '0')}`;
    };

    const startExam = async () => {
        setGenerating(true);
        try {
            const res = await fetch('/api/ai/simulacro', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    areaName: profile.areas.name,
                    weights: weights.map((w) => ({ subjectName: w.subjects.name, subjectCode: w.subjects.code, numPreguntas: w.num_preguntas })),
                }),
            });
            const data = await res.json();
            if (data.questions?.length > 0) {
                setQuestions(data.questions);
                setExamStarted(true);
                setTimeLeft(150 * 60);
                toast.success(`¡Simulacro iniciado! ${data.questions.length} preguntas, 2h30m`);
            } else {
                toast.error('Error al generar el simulacro');
            }
        } catch {
            toast.error('Error de conexión');
        }
        setGenerating(false);
    };

    const selectAnswer = (qIndex, label) => {
        if (finished) return;
        setAnswers((prev) => ({ ...prev, [qIndex]: label }));
    };

    const finishExam = () => {
        if (timerRef.current) clearInterval(timerRef.current);
        setFinished(true);

        let correct = 0;
        questions.forEach((q, i) => {
            const userAns = answers[i];
            const correctOpt = q.options.find((o) => o.is_correct);
            if (userAns === correctOpt?.label) correct++;
        });

        const score = (correct / questions.length) * 100;
        setResults({ correct, total: questions.length, score: score.toFixed(1), answered: Object.keys(answers).length });
    };

    // View: Start screen
    if (!examStarted && !finished) {
        return (
            <div className={styles.container}>
                <div className={styles.startCard}>
                    <div className={styles.startIcon}>📝</div>
                    <h1>Simulacro Tipo Admisión</h1>
                    <p>Replica las condiciones exactas del examen UNSA 2025</p>
                    <div className={styles.examInfo}>
                        <div className={styles.infoItem}><FiFileText /> <span>80 preguntas</span></div>
                        <div className={styles.infoItem}><FiClock /> <span>2 horas 30 minutos</span></div>
                        <div className={styles.infoItem}><FiAlertTriangle /> <span>Cierre automático</span></div>
                    </div>
                    <div className={styles.distPreview}>
                        <h3>Distribución — {profile?.areas?.name}</h3>
                        {weights.slice(0, 6).map((w, i) => (
                            <div key={i} className={styles.distRow}>
                                <span>{w.subjects?.name}</span>
                                <span className={styles.distCount}>{w.num_preguntas} preg.</span>
                            </div>
                        ))}
                    </div>
                    <button className="btn btn-primary btn-lg" onClick={startExam} disabled={generating} style={{ width: '100%' }}>
                        {generating ? 'Generando examen...' : 'Iniciar Simulacro'} <FiPlay />
                    </button>
                </div>
                {generating && (
                    <div className={styles.genOverlay}>
                        <div className={styles.spinner}></div>
                        <p>Generando 80 preguntas con IA... esto puede tardar unos segundos</p>
                    </div>
                )}
            </div>
        );
    }

    // View: Results
    if (finished) {
        return (
            <div className={styles.container}>
                <div className={styles.resultCard}>
                    <h1>📊 Resultados del Simulacro</h1>
                    <div className={styles.resultMain}>
                        <div className={styles.resultCircle}>
                            <span className={styles.resultNum}>{results?.score}%</span>
                        </div>
                    </div>
                    <div className={styles.resultStats}>
                        <div><strong>{results?.correct}</strong> correctas</div>
                        <div><strong>{results?.total - results?.correct}</strong> incorrectas</div>
                        <div><strong>{results?.total - results?.answered}</strong> sin responder</div>
                    </div>
                    <div className={styles.resultActions}>
                        <button className="btn btn-primary" onClick={() => { setExamStarted(false); setFinished(false); setQuestions([]); setAnswers({}); setCurrentQ(0); }}>
                            Nuevo Simulacro
                        </button>
                        <button className="btn btn-secondary" onClick={() => router.push('/dashboard/progreso')}>
                            Ver Progreso
                        </button>
                    </div>
                </div>
            </div>
        );
    }

    // View: Exam in progress
    const q = questions[currentQ];
    const timeClass = timeLeft < 300 ? styles.timerDanger : timeLeft < 900 ? styles.timerWarn : '';

    return (
        <div className={styles.container}>
            {/* Top bar */}
            <div className={styles.examBar}>
                <span>Pregunta {currentQ + 1} / {questions.length}</span>
                <span className={`${styles.timer} ${timeClass}`}><FiClock /> {formatTime(timeLeft)}</span>
                <button className="btn btn-secondary btn-sm" onClick={finishExam}>Terminar</button>
            </div>

            {/* Question navigator */}
            <div className={styles.qNav}>
                {questions.map((_, i) => (
                    <button
                        key={i}
                        className={`${styles.qNavBtn} ${i === currentQ ? styles.qNavCurrent : ''} ${answers[i] ? styles.qNavAnswered : ''}`}
                        onClick={() => setCurrentQ(i)}
                    >
                        {i + 1}
                    </button>
                ))}
            </div>

            {/* Question */}
            <div className={styles.questionCard}>
                {q?.subject && <span className={styles.subjectTag}>{q.subject}</span>}
                <p className={styles.questionText}>{q?.question_text}</p>
                <div className={styles.optionsList}>
                    {q?.options?.map((o) => (
                        <button
                            key={o.label}
                            className={`${styles.optionBtn} ${answers[currentQ] === o.label ? styles.optionSelected : ''}`}
                            onClick={() => selectAnswer(currentQ, o.label)}
                        >
                            <span className={styles.optionLabel}>{o.label}</span>
                            <span>{o.option_text}</span>
                        </button>
                    ))}
                </div>
            </div>

            {/* Navigation */}
            <div className={styles.navBtns}>
                <button className="btn btn-secondary" onClick={() => setCurrentQ(Math.max(0, currentQ - 1))} disabled={currentQ === 0}>← Anterior</button>
                <button className="btn btn-primary" onClick={() => setCurrentQ(Math.min(questions.length - 1, currentQ + 1))} disabled={currentQ >= questions.length - 1}>Siguiente →</button>
            </div>
        </div>
    );
}
