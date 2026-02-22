'use client';

import { useState, useEffect } from 'react';
import { useRouter, usePathname } from 'next/navigation';
import Link from 'next/link';
import { createClient } from '@/lib/supabase/client';
import { FiHome, FiBookOpen, FiEdit3, FiFileText, FiBarChart2, FiMessageCircle, FiLogOut, FiMenu, FiX } from 'react-icons/fi';
import styles from './dashboard.module.css';

const navItems = [
    { href: '/dashboard', icon: <FiHome size={20} />, label: 'Dashboard' },
    { href: '/dashboard/resumenes', icon: <FiBookOpen size={20} />, label: 'Resúmenes' },
    { href: '/dashboard/ejercicios', icon: <FiEdit3 size={20} />, label: 'Ejercicios' },
    { href: '/dashboard/simulacro', icon: <FiFileText size={20} />, label: 'Simulacros' },
    { href: '/dashboard/progreso', icon: <FiBarChart2 size={20} />, label: 'Progreso' },
    { href: '/dashboard/chat', icon: <FiMessageCircle size={20} />, label: 'Tutor IA' },
];

export default function DashboardLayout({ children }) {
    const [user, setUser] = useState(null);
    const [profile, setProfile] = useState(null);
    const [sidebarOpen, setSidebarOpen] = useState(false);
    const pathname = usePathname();
    const router = useRouter();
    const supabase = createClient();

    useEffect(() => {
        async function loadUser() {
            const { data: { user } } = await supabase.auth.getUser();
            if (!user) { router.push('/login'); return; }
            setUser(user);

            const { data: p } = await supabase
                .from('profiles')
                .select('*, areas(name)')
                .eq('id', user.id)
                .single();

            if (p && !p.onboarding_completed) {
                router.push('/onboarding');
                return;
            }
            setProfile(p);
        }
        loadUser();
    }, []);

    const handleLogout = async () => {
        await supabase.auth.signOut();
        router.push('/');
        router.refresh();
    };

    return (
        <div className={styles.layout}>
            {/* Mobile menu toggle */}
            <button className={styles.menuToggle} onClick={() => setSidebarOpen(!sidebarOpen)}>
                {sidebarOpen ? <FiX size={22} /> : <FiMenu size={22} />}
            </button>

            {/* Sidebar */}
            <aside className={`${styles.sidebar} ${sidebarOpen ? styles.sidebarOpen : ''}`}>
                <div className={styles.sidebarHeader}>
                    <Link href="/dashboard" className={styles.logo}>
                        <div className={styles.logoIcon}>U</div>
                        <span>UNSA <strong>Prep</strong></span>
                    </Link>
                </div>

                <nav className={styles.nav}>
                    {navItems.map((item) => (
                        <Link
                            key={item.href}
                            href={item.href}
                            className={`${styles.navItem} ${pathname === item.href ? styles.navItemActive : ''}`}
                            onClick={() => setSidebarOpen(false)}
                        >
                            {item.icon}
                            <span>{item.label}</span>
                        </Link>
                    ))}
                </nav>

                <div className={styles.sidebarFooter}>
                    {profile && (
                        <div className={styles.userCard}>
                            <div className={styles.userAvatar}>
                                {profile.full_name?.[0]?.toUpperCase() || 'U'}
                            </div>
                            <div className={styles.userInfo}>
                                <span className={styles.userName}>{profile.full_name || 'Usuario'}</span>
                                <span className={styles.userArea}>{profile.areas?.name || 'Sin área'}</span>
                            </div>
                        </div>
                    )}
                    <button className={styles.logoutBtn} onClick={handleLogout}>
                        <FiLogOut size={18} /> Cerrar Sesión
                    </button>
                </div>
            </aside>

            {/* Overlay for mobile */}
            {sidebarOpen && <div className={styles.overlay} onClick={() => setSidebarOpen(false)} />}

            {/* Main Content */}
            <main className={styles.main}>
                {children}
            </main>
        </div>
    );
}
