'use client';

import { useState, useEffect } from 'react';
import { createClient } from '@/lib/supabase/client';
import { FiBarChart2, FiTrendingUp, FiTarget, FiAward } from 'react-icons/fi';
import styles from './progreso.module.css';

export default function ProgresoPage() {
    const [profile, setProfile] = useState(null);
    const [examHistory, setExamHistory] = useState([]);
    const [prediction, setPrediction] = useState(null);
    const [loading, setLoading] = useState(false);
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            const { data: { user } } = await supabase.auth.getUser();
            if (!user) return;

            const { data: p } = await supabase.from('profiles').select('*, areas(name)').eq('id', user.id).single();
            setProfile(p);

            const { data: exams } = await supabase
                .from('exams')
                .select('*')
                .eq('user_id', user.id)
                .eq('status', 'completed')
                .order('created_at', { ascending: false })
                .limit(10);
            setExamHistory(exams || []);

            const { data: pred } = await supabase
                .from('predictions')
                .select('*')
                .eq('user_id', user.id)
                .order('created_at', { ascending: false })
                .limit(1)
                .single();
            setPrediction(pred);
        }
        load();
    }, []);

    const requestPrediction = async () => {
        setLoading(true);
        try {
            const res = await fetch('/api/ai/predict', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    areaName: profile?.areas?.name,
                    examHistory: examHistory.map((e) => ({ score: e.score, date: e.created_at })),
                }),
            });
            const data = await res.json();
            setPrediction(data);
        } catch {
            // ignore
        }
        setLoading(false);
    };

    const avgScore = examHistory.length > 0
        ? (examHistory.reduce((s, e) => s + (e.score || 0), 0) / examHistory.length).toFixed(1)
        : 0;

    const bestScore = examHistory.length > 0
        ? Math.max(...examHistory.map((e) => e.score || 0)).toFixed(1)
        : 0;

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <h1><FiBarChart2 size={28} /> Mi Progreso</h1>
                <p>Analiza tu rendimiento y recibe predicciones de ingreso</p>
            </div>

            {/* Stats Overview */}
            <div className={styles.statsRow}>
                <div className={styles.statCard}>
                    <FiTarget size={22} style={{ color: 'var(--accent-purple-light)' }} />
                    <span className={styles.statValue}>{examHistory.length}</span>
                    <span className={styles.statLabel}>Simulacros</span>
                </div>
                <div className={styles.statCard}>
                    <FiTrendingUp size={22} style={{ color: 'var(--accent-green-light)' }} />
                    <span className={styles.statValue}>{avgScore}%</span>
                    <span className={styles.statLabel}>Promedio</span>
                </div>
                <div className={styles.statCard}>
                    <FiAward size={22} style={{ color: 'var(--accent-yellow)' }} />
                    <span className={styles.statValue}>{bestScore}%</span>
                    <span className={styles.statLabel}>Mejor nota</span>
                </div>
            </div>

            {/* Prediction */}
            <div className={styles.predictionCard}>
                <h2>🔮 Predicción de Ingreso</h2>
                {prediction ? (
                    <div className={styles.predContent}>
                        <div className={styles.predCircle}>
                            <span>{prediction.probability}%</span>
                        </div>
                        <p className={styles.predAnalysis}>{prediction.analysis}</p>
                    </div>
                ) : (
                    <p className={styles.predEmpty}>Completa al menos un simulacro para obtener una predicción de ingreso.</p>
                )}
                {examHistory.length > 0 && (
                    <button className="btn btn-primary btn-sm" onClick={requestPrediction} disabled={loading}>
                        {loading ? 'Analizando...' : prediction ? 'Actualizar predicción' : 'Obtener predicción'}
                    </button>
                )}
            </div>

            {/* Exam History */}
            <h2 className={styles.sectionTitle}>Historial de Simulacros</h2>
            {examHistory.length === 0 ? (
                <p className={styles.emptyText}>Aún no has completado ningún simulacro.</p>
            ) : (
                <div className={styles.historyList}>
                    {examHistory.map((e, i) => (
                        <div key={i} className={styles.historyCard}>
                            <div className={styles.histDate}>{new Date(e.created_at).toLocaleDateString('es-PE', { day: 'numeric', month: 'short', year: 'numeric' })}</div>
                            <div className={styles.histScore}>{e.score?.toFixed(1)}%</div>
                            <div className={styles.histBar}>
                                <div className={styles.histBarFill} style={{ width: `${e.score}%` }}></div>
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
