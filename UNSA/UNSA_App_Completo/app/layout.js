import './globals.css';
import { Toaster } from 'react-hot-toast';

export const metadata = {
  title: 'UNSA Prep - Preparación para Admisión 2025',
  description: 'Aplicativo de aprendizaje preuniversitario con IA para la admisión 2025 de la Universidad Nacional de San Agustín.',
  keywords: 'UNSA, admisión, preuniversitario, preparación, Arequipa, examen',
};

export default function RootLayout({ children }) {
  return (
    <html lang="es">
      <body>
        {children}
        <Toaster
          position="top-right"
          toastOptions={{
            style: {
              background: '#1a1a2e',
              color: '#f0f0f5',
              border: '1px solid rgba(255,255,255,0.06)',
              borderRadius: '12px',
              fontSize: '0.9rem',
            },
          }}
        />
      </body>
    </html>
  );
}
