import { useEffect, useState } from 'react';
import { Topo, Carregando } from './comuns';
import { noticias, type Noticia } from '../core/mercado';

const TEMAS = ['Tudo', 'Bitcoin', 'Altcoins', 'DeFi', 'Memecoin', 'Brasil e regras', 'Mercado'];

function quando(t: number) {
  const m = Math.round((Date.now() - t) / 60000);
  if (m < 60) return `há ${Math.max(1, m)} min`;
  const h = Math.round(m / 60);
  if (h < 24) return `há ${h} h`;
  return new Date(t).toLocaleDateString('pt-BR');
}

export function Noticias() {
  const [l, setL] = useState<Noticia[] | null>(null);
  const [tema, setTema] = useState('Tudo');
  const [erro, setErro] = useState(false);
  useEffect(() => {
    noticias().then((n) => { setL(n); setErro(!n.length); }).catch(() => setErro(true));
  }, []);
  const lista = (l || []).filter((n) => tema === 'Tudo' || n.tema === tema);
  return (
    <div className="tela">
      <Topo titulo="Notícias" />
      <div className="chips">
        {TEMAS.map((t) => <button key={t} className={'chip' + (tema === t ? ' ativo' : '')} onClick={() => setTema(t)}>{t}</button>)}
      </div>
      {!l && !erro && <Carregando />}
      {erro && <div className="cartao aviso">Não consegui carregar as notícias agora. Tente daqui a pouco.</div>}
      {lista.map((n) => (
        <a key={n.link} className="noticia" href={n.link} target="_blank" rel="noreferrer">
          {n.imagem ? <img src={n.imagem} alt="" loading="lazy" referrerPolicy="no-referrer" onError={(e) => { e.currentTarget.style.visibility = "hidden"; }} /> : <div style={{ width: 92, height: 70, borderRadius: 12, background: 'var(--cartao2)', flexShrink: 0 }} />}
          <div style={{ minWidth: 0 }}>
            <div className="tit">{n.titulo}</div>
            <div className="pequeno suave" style={{ marginTop: 4 }}>{n.fonte} · {quando(n.data)} · <span className="verde">{n.tema}</span></div>
          </div>
        </a>
      ))}
      {l && !lista.length && !erro && <p className="suave">Nada sobre {tema} agora.</p>}
    </div>
  );
}
