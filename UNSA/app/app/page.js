'use client';

import { useState } from 'react';
import Link from 'next/link';
import { FiBookOpen, FiTarget, FiClock, FiMessageCircle, FiArrowRight, FiCheckCircle, FiZap, FiTrendingUp } from 'react-icons/fi';
import styles from './landing.module.css';

const features = [
  {
    icon: <FiBookOpen size={28} />,
    title: 'Resúmenes IA',
    desc: 'Síntesis precisas de los 7 ejes temáticos, con fórmulas, definiciones y esquemas generados por IA.',
    color: 'var(--accent-purple)',
  },
  {
    icon: <FiTarget size={28} />,
    title: 'Ejercicios Interactivos',
    desc: '5 alternativas por pregunta con retroalimentación inmediata. Practica por tema, subtema o dificultad.',
    color: 'var(--accent-green)',
  },
  {
    icon: <FiClock size={28} />,
    title: 'Simulacros 80 Preguntas',
    desc: 'Exámenes que replican las condiciones reales: 80 preguntas, 2h30m con cierre automático.',
    color: 'var(--accent-orange)',
  },
  {
    icon: <FiMessageCircle size={28} />,
    title: 'Tutor IA 24/7',
    desc: 'Chatbot inteligente que resuelve tus dudas sobre cualquier tema del temario oficial.',
    color: 'var(--accent-blue)',
  },
];

const stats = [
  { value: '80', label: 'Preguntas por Simulacro' },
  { value: '16', label: 'Materias del Temario' },
  { value: '3', label: 'Áreas de Postulación' },
  { value: '24/7', label: 'Tutor IA Disponible' },
];

export default function LandingPage() {
  return (
    <div className={styles.container}>
      {/* Nav */}
      <nav className={styles.nav}>
        <div className={styles.navInner}>
          <Link href="/" className={styles.logo}>
            <div className={styles.logoIcon}>U</div>
            <span>UNSA <strong>Prep</strong></span>
          </Link>
          <div className={styles.navLinks}>
            <Link href="/login" className="btn btn-secondary btn-sm">Iniciar Sesión</Link>
            <Link href="/register" className="btn btn-primary btn-sm">Registrarse</Link>
          </div>
        </div>
      </nav>

      {/* Hero */}
      <section className={styles.hero}>
        <div className={styles.heroBg}></div>
        <div className={styles.heroContent}>
          <div className={styles.heroBadge}>
            <FiZap size={14} />
            Admisión UNSA 2025 — Resolución N° 0220-2024
          </div>
          <h1 className={styles.heroTitle}>
            Prepárate con <span className={styles.gradient}>Inteligencia Artificial</span> para tu ingreso a la UNSA
          </h1>
          <p className={styles.heroDesc}>
            Plan de estudio personalizado, simulacros tipo admisión con 80 preguntas,
            resúmenes generados por IA y un tutor inteligente disponible las 24 horas.
            Todo basado en el temario oficial.
          </p>
          <div className={styles.heroCTA}>
            <Link href="/register" className="btn btn-primary btn-lg">
              Comenzar Ahora <FiArrowRight />
            </Link>
            <Link href="/login" className="btn btn-secondary btn-lg">
              Ya tengo cuenta
            </Link>
          </div>
        </div>

        {/* Stats */}
        <div className={styles.statsRow}>
          {stats.map((s, i) => (
            <div key={i} className={styles.statCard}>
              <span className={styles.statValue}>{s.value}</span>
              <span className={styles.statLabel}>{s.label}</span>
            </div>
          ))}
        </div>
      </section>

      {/* Features */}
      <section className={styles.features} id="features">
        <h2 className={styles.sectionTitle}>Todo lo que necesitas para ingresar</h2>
        <p className={styles.sectionDesc}>Funciones diseñadas según la Matriz de Evaluación oficial</p>
        <div className={styles.featureGrid}>
          {features.map((f, i) => (
            <div key={i} className={`card ${styles.featureCard}`} style={{ animationDelay: `${i * 0.1}s` }}>
              <div className={styles.featureIcon} style={{ color: f.color, background: `${f.color}15` }}>
                {f.icon}
              </div>
              <h3>{f.title}</h3>
              <p>{f.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Areas */}
      <section className={styles.areas}>
        <h2 className={styles.sectionTitle}>Elige tu área de postulación</h2>
        <p className={styles.sectionDesc}>El plan se adapta a la distribución de preguntas de tu área</p>
        <div className={styles.areaGrid}>
          {[
            { name: 'Ingenierías', icon: '⚙️', focus: 'Matemática (25%) + Ciencia y Tecnología (25%)', color: 'var(--gradient-purple)' },
            { name: 'Biomédicas', icon: '🧬', focus: 'Ciencia y Tecnología (28%) + Matemática (12.5%)', color: 'var(--gradient-green)' },
            { name: 'Sociales', icon: '📜', focus: 'Ciencias Sociales (23%) + Comunicación (22%)', color: 'var(--gradient-orange)' },
          ].map((a, i) => (
            <div key={i} className={styles.areaCard}>
              <div className={styles.areaCardGlow} style={{ background: a.color }}></div>
              <span className={styles.areaIcon}>{a.icon}</span>
              <h3>{a.name}</h3>
              <p className={styles.areaFocus}>{a.focus}</p>
              <ul className={styles.areaList}>
                <li><FiCheckCircle size={14} /> 80 preguntas por simulacro</li>
                <li><FiCheckCircle size={14} /> Plan personalizado por IA</li>
                <li><FiCheckCircle size={14} /> Análisis predictivo de ingreso</li>
              </ul>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className={styles.cta}>
        <div className={styles.ctaContent}>
          <h2>¿Listo para prepararte?</h2>
          <p>Empieza hoy y aumenta tus probabilidades de ingreso con inteligencia artificial.</p>
          <Link href="/register" className="btn btn-primary btn-lg">
            Crear Cuenta Gratis <FiArrowRight />
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className={styles.footer}>
        <p>UNSA Prep © 2025 — Basado en el Temario de Admisión 2025 (Resolución N° 0220-2024)</p>
      </footer>
    </div>
  );
}
