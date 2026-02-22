'use client';

import { useState, useEffect } from 'react';
import { createClient } from '@/lib/supabase/client';
import { FiBook, FiSearch, FiLayers, FiType } from 'react-icons/fi';
import styles from './rv.module.css';

export default function RVHub() {
    const [wordOfDay, setWordOfDay] = useState(null);
    const [roots, setRoots] = useState([]);
    const [searchRoot, setSearchRoot] = useState('');
    const supabase = createClient();

    useEffect(() => {
        async function load() {
            // Cargar palabra del día (aleatoria para demo, luego por fecha)
            const { data: words } = await supabase.from('rv_vocabulary').select('*').limit(10);
            if (words?.length) {
                setWordOfDay(words[Math.floor(Math.random() * words.length)]);
            }

            // Cargar algunas raíces
            const { data: r } = await supabase.from('rv_roots').select('*').limit(20);
            setRoots(r || []);
        }
        load();
    }, []);

    const filteredRoots = roots.filter(r =>
        r.root.toLowerCase().includes(searchRoot.toLowerCase()) ||
        r.meaning.toLowerCase().includes(searchRoot.toLowerCase())
    );

    return (
        <div className={styles.container}>
            <header className={styles.header}>
                <h1>Habilidad Verbal Especializada 🧠</h1>
                <p>Domina el léxico, las raíces y la comprensión de textos nivel UNSA.</p>
            </header>

            <div className={styles.grid}>
                {/* Palabra del Día */}
                <div className={styles.card}>
                    <div className={styles.cardHeader}>
                        <FiType className={styles.icon} />
                        <h3>Palabra del Día</h3>
                    </div>
                    {wordOfDay ? (
                        <div className={styles.wordContent}>
                            <h2 className={styles.word}>{wordOfDay.word}</h2>
                            <p className={styles.definition}>{wordOfDay.definition}</p>
                            {wordOfDay.example && <p className={styles.example}><em>"{wordOfDay.example}"</em></p>}
                            <button className="btn btn-secondary btn-sm" onClick={() => {/* Cargar otra */ }}>Ver otra</button>
                        </div>
                    ) : <p>Cargando léxico...</p>}
                </div>

                {/* Buscador de Raíces */}
                <div className={styles.card}>
                    <div className={styles.cardHeader}>
                        <FiLayers className={styles.icon} />
                        <h3>Diccionario de Etimología</h3>
                    </div>
                    <div className={styles.searchBox}>
                        <FiSearch />
                        <input
                            type="text"
                            placeholder="Busca una raíz (ej: Bio, Logo...)"
                            value={searchRoot}
                            onChange={(e) => setSearchRoot(e.target.value)}
                        />
                    </div>
                    <div className={styles.rootsList}>
                        {filteredRoots.map((r, i) => (
                            <div key={i} className={styles.rootItem}>
                                <strong>{r.root}</strong>: {r.meaning} <span className={styles.originTag}>{r.origin}</span>
                            </div>
                        ))}
                    </div>
                </div>

                {/* Práctica Especializada */}
                <div className={styles.card}>
                    <div className={styles.cardHeader}>
                        <FiBook className={styles.icon} />
                        <h3>Comprensión Lectora Pre-U</h3>
                    </div>
                    <p>Entrena con textos de nivel académico (Científicos, Filosóficos, Literarios).</p>
                    <button className="btn btn-primary">Iniciar Nueva Lectura</button>
                </div>
            </div>
        </div>
    );
}
