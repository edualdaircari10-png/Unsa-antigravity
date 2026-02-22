// UNSA Admisión 2025 - Constantes del aplicativo

export const AREAS = {
    INGENIERIAS: 'Ingenierías',
    BIOMEDICAS: 'Biomédicas',
    SOCIALES: 'Sociales',
};

export const EJES_TEMATICOS = [
    'Aptitud Académica',
    'Matemática',
    'Ciencia y Tecnología',
    'Ciencias Sociales',
    'Comunicación',
];

export const EXAM_CONFIG = {
    TOTAL_QUESTIONS: 80,
    TIME_LIMIT_MINUTES: 150, // 2h 30m
    OPTIONS_PER_QUESTION: 5,
    OPTION_LABELS: ['A', 'B', 'C', 'D', 'E'],
};

export const DIFFICULTY_LEVELS = ['easy', 'medium', 'hard'];

export const MASTERY_THRESHOLDS = {
    BEGINNER: 0,
    DEVELOPING: 30,
    PROFICIENT: 60,
    ADVANCED: 80,
    MASTERED: 95,
};

export const AREA_COLORS = {
    'Ingenierías': { primary: '#6C5CE7', gradient: 'linear-gradient(135deg, #6C5CE7, #a29bfe)' },
    'Biomédicas': { primary: '#00B894', gradient: 'linear-gradient(135deg, #00B894, #55efc4)' },
    'Sociales': { primary: '#E17055', gradient: 'linear-gradient(135deg, #E17055, #fab1a0)' },
};

export const SUBJECT_ICONS = {
    RL: '🧠', RM: '🔢', RV: '📖', CL: '📝',
    MAT: '📐', FIS: '⚡', QUI: '🧪', BIO: '🧬',
    HIS: '🏛️', GEO: '🌍', CIV: '⚖️', FIL: '💭',
    PSI: '🧠', LEN: '✍️', LIT: '📚', ING: '🇬🇧',
};
