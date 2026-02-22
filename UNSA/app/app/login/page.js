'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import { FiMail, FiLock, FiArrowRight } from 'react-icons/fi';
import toast from 'react-hot-toast';
import styles from '../auth.module.css';

export default function LoginPage() {
    const [email, setEmail] = useState('');
    const [password, setPassword] = useState('');
    const [loading, setLoading] = useState(false);
    const router = useRouter();
    const supabase = createClient();

    const handleLogin = async (e) => {
        e.preventDefault();
        setLoading(true);
        const { error } = await supabase.auth.signInWithPassword({ email, password });
        if (error) {
            toast.error(error.message);
            setLoading(false);
        } else {
            toast.success('¡Bienvenido de vuelta!');
            router.push('/dashboard');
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
                    <h1>Iniciar Sesión</h1>
                    <p>Accede a tu plan de estudio personalizado</p>
                </div>

                <form onSubmit={handleLogin} className={styles.form}>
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
                                placeholder="••••••••"
                                value={password}
                                onChange={(e) => setPassword(e.target.value)}
                                required
                            />
                        </div>
                    </div>

                    <button type="submit" className="btn btn-primary" disabled={loading} style={{ width: '100%' }}>
                        {loading ? 'Ingresando...' : 'Ingresar'} <FiArrowRight />
                    </button>
                </form>

                <p className={styles.footerText}>
                    ¿No tienes cuenta? <Link href="/register" className={styles.link}>Regístrate aquí</Link>
                </p>
            </div>
        </div>
    );
}
