'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { createClient } from '@/lib/supabase/client';
import { AREA_COLORS } from '@/lib/constants';
import { FiArrowRight, FiCheck } from 'react-icons/fi';
import toast from 'react-hot-toast';
import styles from './onboarding.module.css';

const areas = [
    { id: 'a1000000-0000-0000-0000-000000000001', name: 'Ingenierías', icon: '⚙️', desc: 'Ing. Civil, Sistemas, Arquitectura, Industrial...', focus: 'Matemática (25%) + Ciencia y Tecnología (25%)' },
    { id: 'a1000000-0000-0000-0000-000000000002', name: 'Biomédicas', icon: '🧬', desc: 'Medicina, Enfermería, Farmacia, Odontología...', focus: 'Ciencia y Tecnología (28%) + Matemática (12.5%)' },
    { id: 'a1000000-0000-0000-0000-000000000003', name: 'Sociales', icon: '📜', desc: 'Derecho, Educación, Psicología, Comunicación...', focus: 'Ciencias Sociales (23%) + Comunicación (22%)' },
];

export default function OnboardingPage() {
    const [selected, setSelected] = useState(null);
    const [loading, setLoading] = useState(false);
    const router = useRouter();
    const supabase = createClient();

    const handleContinue = async () => {
        if (!selected) return toast.error('Selecciona un área');
        setLoading(true);

        const { data: { user } } = await supabase.auth.getUser();
        if (!user) {
            router.push('/login');
            return;
        }

        const { error } = await supabase
            .from('profiles')
            .update({ area_id: selected, onboarding_completed: true, updated_at: new Date().toISOString() })
            .eq('id', user.id);

        if (error) {
            toast.error('Error al guardar. Intenta de nuevo.');
            setLoading(false);
        } else {
            toast.success('¡Área seleccionada! Preparando tu plan...');
            router.push('/dashboard');
            router.refresh();
        }
    };

    return (
        <div className={styles.container}>
            <div className={styles.bgGlow}></div>
            <div className={styles.content}>
                <div className={styles.header}>
                    <div className={styles.step}>Paso 1 de 1</div>
                    <h1>¿A qué área postulas?</h1>
                    <p>Tu plan de estudio se personalizará según la distribución de preguntas de tu área.</p>
                </div>

                <div className={styles.grid}>
                    {areas.map((a) => (
                        <button
                            key={a.id}
                            className={`${styles.areaCard} ${selected === a.id ? styles.areaCardSelected : ''}`}
                            onClick={() => setSelected(a.id)}
                        >
                            {selected === a.id && (
                                <div className={styles.checkIcon}><FiCheck size={16} /></div>
                            )}
                            <span className={styles.areaIcon}>{a.icon}</span>
                            <h3>{a.name}</h3>
                            <p className={styles.areaDesc}>{a.desc}</p>
                            <span className={styles.areaFocus}>{a.focus}</span>
                        </button>
                    ))}
                </div>

                <button
                    className="btn btn-primary btn-lg"
                    onClick={handleContinue}
                    disabled={!selected || loading}
                    style={{ width: '100%', maxWidth: '400px', margin: '0 auto' }}
                >
                    {loading ? 'Configurando...' : 'Continuar'} <FiArrowRight />
                </button>
            </div>
        </div>
    );
}
