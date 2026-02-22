'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import { SUBJECT_ICONS } from '@/lib/constants';
import { FiBookOpen, FiEdit3, FiFileText, FiMessageCircle, FiTrendingUp, FiClock, FiTarget, FiZap, FiType } from 'react-icons/fi';
import styles from './home.module.css';

export default function DashboardHome() {
    const [profile, setProfile] = useState(null);
    const [weights, setWeights] = useState([]);
    const [stats, setStats] = useState({ exams: 0, questions: 0, avgScore: 0 });
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            const { data: { user } } = await supabase.auth.getUser();
            if (!user) return;

            const { data: p } = await supabase
                .from('profiles')
                .select('*, areas(id, name)')
                .eq('id', user.id)
                .single();
            setProfile(p);

            if (p?.area_id) {
                const { data: w } = await supabase
                    .from('area_subject_weights')
                    .select('*, subjects(name, code, eje_tematico)')
                    .eq('area_id', p.area_id)
                    .order('num_preguntas', { ascending: false });
                setWeights(w || []);
            }

            const { count: examCount } = await supabase
                .from('exams')
                .select('*', { count: 'exact', head: true })
                .eq('user_id', user.id)
                .eq('status', 'completed');

            const { count: qCount } = await supabase
                .from('user_answers')
                .select('*', { count: 'exact', head: true })
                .eq('user_id', user.id);

            const { data: avgData } = await supabase
                .from('exams')
                .select('score')
                .eq('user_id', user.id)
                .eq('status', 'completed');

            const avg = avgData?.length > 0
                ? avgData.reduce((s, e) => s + (e.score || 0), 0) / avgData.length
                : 0;

            setStats({ exams: examCount || 0, questions: qCount || 0, avgScore: avg.toFixed(1) });
        }
        load();
    }, []);

    const quickLinks = [
        { href: '/dashboard/resumenes', icon: <FiBookOpen size={22} />, label: 'Resúmenes', desc: 'Estudiar temas', color: 'var(--accent-purple)' },
        { href: '/dashboard/rv', icon: <FiType size={22} />, label: 'RV Especialista', desc: 'Léxico y Raíces', color: '#ec4899' },
        { href: '/dashboard/ejercicios', icon: <FiEdit3 size={22} />, label: 'Ejercicios', desc: 'Practicar', color: 'var(--accent-green)' },
        { href: '/dashboard/simulacro', icon: <FiFileText size={22} />, label: 'Simulacro', desc: '80 preguntas', color: 'var(--accent-orange)' },
        { href: '/dashboard/chat', icon: <FiMessageCircle size={22} />, label: 'Tutor IA', desc: 'Consultar', color: 'var(--accent-blue)' },
    ];

    return (
        <div className={styles.container}>
            {/* Welcome */}
            <div className={styles.welcome}>
                <div>
                    <h1>¡Hola, {profile?.full_name?.split(' ')[0] || 'Estudiante'}! 👋</h1>
                    <p>Área: <strong>{profile?.areas?.name || '...'}</strong> — Tu plan está listo</p>
                </div>
                <Link href="/dashboard/simulacro" className="btn btn-primary">
                    <FiZap size={18} /> Iniciar Simulacro
                </Link>
            </div>

            {/* Stats */}
            <div className={styles.statsGrid}>
                <div className={styles.statCard}>
                    <FiFileText size={22} className={styles.statIcon} style={{ color: 'var(--accent-purple-light)' }} />
                    <span className={styles.statValue}>{stats.exams}</span>
                    <span className={styles.statLabel}>Simulacros</span>
                </div>
                <div className={styles.statCard}>
                    <FiTarget size={22} className={styles.statIcon} style={{ color: 'var(--accent-green-light)' }} />
                    <span className={styles.statValue}>{stats.questions}</span>
                    <span className={styles.statLabel}>Preguntas</span>
                </div>
                <div className={styles.statCard}>
                    <FiTrendingUp size={22} className={styles.statIcon} style={{ color: 'var(--accent-orange-light)' }} />
                    <span className={styles.statValue}>{stats.avgScore}%</span>
                    <span className={styles.statLabel}>Promedio</span>
                </div>
                <div className={styles.statCard}>
                    <FiClock size={22} className={styles.statIcon} style={{ color: 'var(--accent-blue-light)' }} />
                    <span className={styles.statValue}>150</span>
                    <span className={styles.statLabel}>Min/simulacro</span>
                </div>
            </div>

            {/* Quick Links */}
            <h2 className={styles.sectionTitle}>Acceso Rápido</h2>
            <div className={styles.quickGrid}>
                {quickLinks.map((l, i) => (
                    <Link key={i} href={l.href} className={styles.quickCard}>
                        <div className={styles.quickIcon} style={{ color: l.color, background: `${l.color}15` }}>
                            {l.icon}
                        </div>
                        <div>
                            <span className={styles.quickLabel}>{l.label}</span>
                            <span className={styles.quickDesc}>{l.desc}</span>
                        </div>
                    </Link>
                ))}
            </div>

            {/* Distribution */}
            <h2 className={styles.sectionTitle}>Distribución de tu Examen</h2>
            <div className={styles.distGrid}>
                {weights.map((w, i) => (
                    <div key={i} className={styles.distCard}>
                        <div className={styles.distHeader}>
                            <span className={styles.distIcon}>{SUBJECT_ICONS[w.subjects?.code] || '📘'}</span>
                            <span className={styles.distName}>{w.subjects?.name}</span>
                        </div>
                        <div className={styles.distBar}>
                            <div
                                className={styles.distBarFill}
                                style={{ width: `${(w.num_preguntas / 80) * 100}%` }}
                            ></div>
                        </div>
                        <div className={styles.distMeta}>
                            <span>{w.num_preguntas} preguntas</span>
                            <span>{w.peso_porcentual}%</span>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
}
