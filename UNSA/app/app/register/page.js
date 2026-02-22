'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import { FiMail, FiLock, FiUser, FiArrowRight } from 'react-icons/fi';
import toast from 'react-hot-toast';
import styles from '../auth.module.css';

export default function RegisterPage() {
    const [fullName, setFullName] = useState('');
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loading, setLoading] = useState(false);
    const router = useRouter();
    const supabase = createClient();

    const handleRegister = async (e) => {
        e.preventDefault();
        setLoading(true);

        const { error } = await supabase.auth.signUp({
            email,
            password,
            options: {
                data: { full_name: fullName },
            },
        });

        if (error) {
            toast.error(error.message);
            setLoading(false);
        } else {
            toast.success('¡Cuenta creada! Revisa tu correo para confirmar.');
            router.push('/onboarding');
            router.refresh();
        }
    };

    return (
        <div className={styles.container}>
            <div className={styles.bgGlow}></div>
            <div className={styles.card}>
                <div className={styles.header}>
                    <Link href="/" className={styles.logo}>
                        <div className={styles.logoIcon}>U</div>
                    </Link>
                    <h1>Crear Cuenta</h1>
                    <p>Comienza tu preparación para la UNSA 2025</p>
                </div>

                <form onSubmit={handleRegister} className={styles.form}>
                    <div className="input-group">
                        <label>Nombre completo</label>
                        <div className={styles.inputWrapper}>
                            <FiUser className={styles.inputIcon} />
                            <input
                                type="text"
                                className="input"
                                style={{ paddingLeft: '44px' }}
                                placeholder="Tu nombre"
                                value={fullName}
                                onChange={(e) => setFullName(e.target.value)}
                                required
                            />
                        </div>
                    </div>

                    <div className="input-group">
                        <label>Correo electrónico</label>
                        <div className={styles.inputWrapper}>
                            <FiMail className={styles.inputIcon} />
                            <input
                                type="email"
                                className="input"
                                style={{ paddingLeft: '44px' }}
                                placeholder="tu@correo.com"
                                value={email}
                                onChange={(e) => setEmail(e.target.value)}
                                required
                            />
                        </div>
                    </div>

                    <div className="input-group">
                        <label>Contraseña</label>
                        <div className={styles.inputWrapper}>
                            <FiLock className={styles.inputIcon} />
                            <input
                                type="password"
                                className="input"
                                style={{ paddingLeft: '44px' }}
                                placeholder="Mínimo 6 caracteres"
                                value={password}
                                onChange={(e) => setPassword(e.target.value)}
                                minLength={6}
                                required
                            />
                        </div>
                    </div>

                    <button type="submit" className="btn btn-primary" disabled={loading} style={{ width: '100%' }}>
                        {loading ? 'Creando...' : 'Crear Cuenta'} <FiArrowRight />
                    </button>
                </form>

                <p className={styles.footerText}>
                    ¿Ya tienes cuenta? <Link href="/login" className={styles.link}>Inicia sesión</Link>
                </p>
            </div>
        </div>
    );
}
