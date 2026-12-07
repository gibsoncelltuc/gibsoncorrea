import './polyfill';
import { createRoot } from 'react-dom/client';
import App from './ui/App';
import './ui/estilo.css';

createRoot(document.getElementById('raiz')!).render(<App />);

if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('./sw.js').catch(() => {});
}
