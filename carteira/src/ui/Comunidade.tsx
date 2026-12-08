import { useEffect, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, toast, copiar } from './comuns';
import { chaveNostr, assinar, publicar, feed, tagDe, divulgar, type Evento } from '../core/comunidade';
import { meusTokens } from '../core/token';

const tempo = (s: number) => { const d = Date.now() / 1000 - s; return d < 3600 ? `${Math.max(1, Math.round(d / 60))} min` : d < 86400 ? `${Math.round(d / 3600)} h` : `${Math.round(d / 86400)} d`; };

export function Comunidade() {
  const { voltar, chaves } = useApp();
  const tokens = meusTokens();
  const [tag, setTag] = useState(tagDe(tokens[0]?.simbolo || 'vortyx'));
  const [posts, setPosts] = useState<Evento[] | null>(null);
  const [texto, setTexto] = useState('');
  const [enviando, setEnviando] = useState(false);
  const k = chaveNostr(chaves.sol.priv);
  const ler = () => { setPosts(null); feed(tag).then(setPosts).catch(() => setPosts([])); };
  useEffect(ler, [tag]);
  const postar = async () => {
    if (!texto.trim()) return;
    setEnviando(true);
    const e = assinar(k.priv, 1, `${texto.trim()}\n\n#${tag}`, [['t', tag], ['client', 'Vortyx']]);
    const n = await publicar(e);
    setEnviando(false);
    if (n) { toast(`Publicado em ${n} servidores`); setTexto(''); setPosts((p) => [e, ...(p || [])]); } else toast('Nenhum servidor aceitou agora. Tente de novo.');
  };
  const t0 = tokens[0];
  const link = t0 ? (t0.rede === 'mainnet' ? `https://dexscreener.com/solana/${t0.mint}` : `https://solscan.io/token/${t0.mint}?cluster=devnet`) : 'https://gibsoncelltuc.github.io/gibsoncorrea/';
  const textoDiv = t0 ? `Conheçam a ${t0.nome} ($${t0.simbolo}), a moeda do nosso game na Solana!` : 'Estou usando o Vortyx: banco e cripto num app só.';

  return (
    <div className="tela sem-menu">
      <Topo titulo="Comunidade" voltar={voltar} />
      <h2>Divulgar nas redes</h2>
      <div className="cartao pequeno">
        <div style={{ marginBottom: 8 }}>{textoDiv} <span className="suave">{link}</span></div>
        <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>
          {divulgar(textoDiv, link).map((d) => <a key={d.n} className="botao secundario" style={{ margin: 0, minHeight: 44, fontSize: 15, textDecoration: 'none' }} href={d.u} target="_blank" rel="noreferrer">{d.n}</a>)}
          {'share' in navigator && <button className="botao secundario" style={{ margin: 0, minHeight: 44, fontSize: 15 }} onClick={() => navigator.share({ text: textoDiv, url: link }).catch(() => {})}><Icone n="compartilhar" t={18} /> Outros</button>}
        </div>
      </div>

      <h2>Mural descentralizado #{tag}</h2>
      <div className="cartao pequeno suave" style={{ marginBottom: 8 }}>Postagens assinadas com a sua chave e guardadas em 4 servidores públicos do protocolo Nostr: grátis, sem cadastro e ninguém derruba. Quem usa Damus, Primal ou Amethyst vê e responde.</div>
      <div className="chips">
        {[...new Set([...tokens.map((t) => tagDe(t.simbolo)), 'vortyx', 'solana', 'memecoin'])].map((x) => <button key={x} className={'chip' + (tag === x ? ' ativo' : '')} onClick={() => setTag(x)}>#{x}</button>)}
      </div>
      <div className="cartao">
        <textarea className="entrada" rows={3} maxLength={600} value={texto} onChange={(e) => setTexto(e.target.value)} placeholder={`Escreva para a comunidade #${tag}…`} />
        <button className="botao" style={{ marginTop: 8 }} disabled={enviando || !texto.trim()} onClick={postar}>{enviando ? <span className="carregando" /> : 'Publicar'}</button>
        <button className="pequeno suave" style={{ marginTop: 8, wordBreak: 'break-all', textAlign: 'left' }} onClick={() => copiar(k.pub)}>Seu perfil: {k.pub.slice(0, 16)}… (copiar)</button>
      </div>
      {!posts && <p className="pequeno suave centro"><span className="carregando" /> Lendo o mural…</p>}
      {posts && !posts.length && <p className="pequeno suave centro">Ninguém postou em #{tag} ainda. Seja o primeiro.</p>}
      {posts?.map((p) => (
        <div key={p.id} className="cartao" style={{ margin: '0 0 8px' }}>
          <div className="pequeno suave">{p.pubkey === k.pub ? 'Você' : p.pubkey.slice(0, 8) + '…'} · {tempo(p.created_at)}</div>
          <div style={{ whiteSpace: 'pre-wrap', wordBreak: 'break-word', marginTop: 4 }}>{p.content.slice(0, 800)}</div>
        </div>
      ))}
    </div>
  );
}
