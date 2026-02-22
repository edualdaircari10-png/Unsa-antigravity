'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import { SUBJECT_ICONS } from '@/lib/constants';
import { FiBookOpen, FiChevronRight } from 'react-icons/fi';
import styles from './resumenes.module.css';

export default function ResumenesPage() {
    const [subjects, setSubjects] = useState([]);
    const [loading, setLoading] = useState(true);
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            const { data } = await supabase
                .from('subjects')
                .select('*, topics(id, name, week_number)')
                .order('eje_tematico')
                .order('name');
            setSubjects(data || []);
            setLoading(false);
        }
        load();
    }, []);

    const grouped = subjects.reduce((acc, s) => {
        if (!acc[s.eje_tematico]) acc[s.eje_tematico] = [];
        acc[s.eje_tematico].push(s);
        return acc;
    }, {});

    return (
        <div className={styles.container}>
            <div className={styles.header}>
                <h1><FiBookOpen size={28} /> Resúmenes por Tema</h1>
                <p>Explora resúmenes generados por IA de cada materia del temario oficial</p>
            </div>

            {loading ? (
                <div className={styles.loading}>Cargando materias...</div>
            ) : (
                Object.entries(grouped).map(([eje, subs]) => (
                    <div key={eje} className={styles.ejeSection}>
                        <h2 className={styles.ejeTitle}>{eje}</h2>
                        <div className={styles.subjectGrid}>
                            {subs.map((s) => (
                                <Link key={s.id} href={`/dashboard/resumenes/${s.id}`} className={styles.subjectCard}>
                                    <div className={styles.subjectIcon}>{SUBJECT_ICONS[s.code] || '📘'}</div>
                                    <div className={styles.subjectInfo}>
                                        <span className={styles.subjectName}>{s.name}</span>
                                        <span className={styles.topicCount}>{s.topics?.length || 0} temas</span>
                                    </div>
                                    <FiChevronRight size={18} className={styles.chevron} />
                                </Link>
                            ))}
                        </div>
                    </div>
                ))
            )}
        </div>
    );
}
