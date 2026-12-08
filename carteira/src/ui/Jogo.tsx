import { useEffect, useRef, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, toast } from './comuns';
import { meusTokens, distribuir } from '../core/token';

// "Caça-Moedas": jogo original do Vortyx. Pegue as moedas do seu token, desvie dos "rugs" (bombas) e das velas vermelhas.
interface Recorde { nome: string; pontos: number; t: number; carteira?: string }
const CH = 'jogo_recordes';
const recordes = (): Recorde[] => { try { return JSON.parse(localStorage.getItem(CH) || '[]'); } catch { return []; } };
const salvarRecorde = (r: Recorde) => localStorage.setItem(CH, JSON.stringify([...recordes(), r].sort((a, b) => b.pontos - a.pontos).slice(0, 20)));

type Obj = { x: number; y: number; v: number; tipo: 'moeda' | 'ouro' | 'rug' | 'vela'; r: number };

export function Jogo() {
  const { voltar, chaves, confirmar } = useApp();
  const tokens = meusTokens();
  const simbolo = tokens[0]?.simbolo || 'VYX';
  const tela = useRef<HTMLCanvasElement>(null);
  const [estado, setEstado] = useState<'menu' | 'jogando' | 'fim'>('menu');
  const [pontos, setPontos] = useState(0);
  const [lista, setLista] = useState(recordes());
  const [nome, setNome] = useState(localStorage.getItem('jogo_nome') || '');
  const [premio, setPremio] = useState<Recorde | null>(null);
  const [qtd, setQtd] = useState('100');
  const [dest, setDest] = useState('');
  const [ocupado, setOcupado] = useState(false);

  useEffect(() => {
    if (estado !== 'jogando') return;
    const c = tela.current!; const g = c.getContext('2d')!;
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    const W = c.clientWidth, H = c.clientHeight;
    c.width = W * dpr; c.height = H * dpr; g.scale(dpr, dpr);
    let px = W / 2, alvo = W / 2, vidas = 3, pts = 0, combo = 0, t0 = performance.now(), ult = t0, prox = 0, fim = false, brilho = 0, dano = 0;
    const objs: Obj[] = [];
    const textos: { x: number; y: number; s: string; a: number; cor: string }[] = [];
    const mover = (e: PointerEvent) => { const r = c.getBoundingClientRect(); alvo = Math.max(24, Math.min(W - 24, e.clientX - r.left)); };
    const tecla = (e: KeyboardEvent) => { if (e.key === 'ArrowLeft') alvo = Math.max(24, alvo - 60); if (e.key === 'ArrowRight') alvo = Math.min(W - 24, alvo + 60); };
    c.addEventListener('pointermove', mover); c.addEventListener('pointerdown', mover); window.addEventListener('keydown', tecla);
    let raf = 0;
    const passo = (agora: number) => {
      const dt = Math.min(0.05, (agora - ult) / 1000); ult = agora;
      const tempo = (agora - t0) / 1000, nivel = 1 + tempo / 25;
      px += (alvo - px) * Math.min(1, dt * 14);
      if (agora > prox) {
        const s = Math.random();
        const tipo: Obj['tipo'] = s < 0.55 ? 'moeda' : s < 0.62 ? 'ouro' : s < 0.85 ? 'rug' : 'vela';
        objs.push({ x: 20 + Math.random() * (W - 40), y: -20, v: (140 + Math.random() * 80) * nivel, tipo, r: tipo === 'vela' ? 10 : 15 });
        prox = agora + Math.max(220, 700 / nivel);
      }
      const py = H - 54;
      for (let i = objs.length - 1; i >= 0; i--) {
        const o = objs[i]; o.y += o.v * dt;
        if (Math.abs(o.x - px) < o.r + 22 && Math.abs(o.y - py) < o.r + 16) {
          objs.splice(i, 1);
          if (o.tipo === 'moeda' || o.tipo === 'ouro') {
            combo++; const ganho = (o.tipo === 'ouro' ? 50 : 10) * (1 + Math.floor(combo / 10)); pts += ganho; brilho = 1;
            textos.push({ x: o.x, y: o.y, s: '+' + ganho, a: 1, cor: o.tipo === 'ouro' ? '#f5c542' : '#2ee59d' });
            navigator.vibrate?.(8);
          } else {
            vidas--; combo = 0; dano = 1; navigator.vibrate?.(120);
            textos.push({ x: o.x, y: o.y, s: o.tipo === 'rug' ? 'RUG!' : 'VELA!', a: 1, cor: '#ff5470' });
            if (vidas <= 0) fim = true;
          }
        } else if (o.y > H + 30) { objs.splice(i, 1); if (o.tipo === 'moeda') combo = 0; }
      }
      // desenho
      g.fillStyle = '#060b14'; g.fillRect(0, 0, W, H);
      g.strokeStyle = 'rgba(46,229,157,.07)'; g.lineWidth = 1;
      for (let y = (tempo * 40) % 40; y < H; y += 40) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
      if (dano > 0) { g.fillStyle = `rgba(255,84,112,${dano * 0.25})`; g.fillRect(0, 0, W, H); dano -= dt * 3; }
      for (const o of objs) {
        if (o.tipo === 'moeda' || o.tipo === 'ouro') {
          const gr = g.createRadialGradient(o.x - 4, o.y - 4, 2, o.x, o.y, o.r);
          gr.addColorStop(0, o.tipo === 'ouro' ? '#fff2b0' : '#b8ffe2'); gr.addColorStop(1, o.tipo === 'ouro' ? '#d4a017' : '#12a86f');
          g.fillStyle = gr; g.beginPath(); g.arc(o.x, o.y, o.r, 0, 7); g.fill();
          g.fillStyle = '#04140d'; g.font = 'bold 9px system-ui'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(o.tipo === 'ouro' ? 'x5' : simbolo.slice(0, 4), o.x, o.y + 0.5);
        } else if (o.tipo === 'rug') {
          g.fillStyle = '#ff5470'; g.beginPath(); g.arc(o.x, o.y, o.r, 0, 7); g.fill();
          g.strokeStyle = '#ffd0d8'; g.lineWidth = 2; g.beginPath(); g.moveTo(o.x + 8, o.y - 10); g.lineTo(o.x + 13, o.y - 17); g.stroke();
          g.fillStyle = '#fff'; g.font = 'bold 9px system-ui'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('RUG', o.x, o.y + 0.5);
        } else {
          g.fillStyle = '#ff5470'; g.fillRect(o.x - 6, o.y - 18, 12, 36); g.fillRect(o.x - 1, o.y - 26, 2, 52);
        }
      }
      // jogador: carteira-foguete
      g.save(); g.translate(px, py);
      g.shadowColor = brilho > 0 ? '#2ee59d' : 'transparent'; g.shadowBlur = 24 * brilho; brilho = Math.max(0, brilho - dt * 4);
      g.fillStyle = '#2ee59d'; g.beginPath(); g.moveTo(0, -22); g.lineTo(22, 14); g.lineTo(0, 6); g.lineTo(-22, 14); g.closePath(); g.fill();
      g.shadowBlur = 0; g.fillStyle = '#f5c542'; g.beginPath(); g.moveTo(-8, 12); g.lineTo(0, 24 + Math.random() * 8); g.lineTo(8, 12); g.fill();
      g.restore();
      for (let i = textos.length - 1; i >= 0; i--) {
        const x = textos[i]; x.y -= 40 * dt; x.a -= dt * 1.5; if (x.a <= 0) { textos.splice(i, 1); continue; }
        g.globalAlpha = x.a; g.fillStyle = x.cor; g.font = 'bold 18px system-ui'; g.textAlign = 'center'; g.fillText(x.s, x.x, x.y); g.globalAlpha = 1;
      }
      g.fillStyle = '#fff'; g.font = 'bold 22px system-ui'; g.textAlign = 'left'; g.textBaseline = 'top'; g.fillText(String(pts), 14, 12);
      g.font = '13px system-ui'; g.fillStyle = '#9fb0c8'; g.fillText(`combo ${combo}  ·  nível ${nivel.toFixed(1)}`, 14, 40);
      g.textAlign = 'right'; g.font = '20px system-ui'; g.fillStyle = '#ff5470'; g.fillText('♥'.repeat(Math.max(0, vidas)), W - 14, 12);
      setPontos(pts);
      if (fim) { setEstado('fim'); return; }
      raf = requestAnimationFrame(passo);
    };
    raf = requestAnimationFrame(passo);
    return () => { cancelAnimationFrame(raf); c.removeEventListener('pointermove', mover); c.removeEventListener('pointerdown', mover); window.removeEventListener('keydown', tecla); };
  }, [estado]);

  useEffect(() => {
    if (estado === 'fim' && pontos > 0) { salvarRecorde({ nome: nome || 'Jogador', pontos, t: Date.now(), carteira: chaves.sol.endereco }); setLista(recordes()); }
  }, [estado]);

  const pagar = async () => {
    const tk = tokens[0]; const q = Number(qtd.replace(',', '.'));
    if (!tk || dest.trim().length < 32 || !(q > 0)) return;
    if (!(await confirmar(`Pagar ${q} ${tk.simbolo} de prêmio para ${premio?.nome || "jogador"}`))) return;
    setOcupado(true);
    try { await distribuir(tk.mint, tk.decimais, [{ para: dest.trim(), qtd: q }], chaves.sol.priv, tk.rede); toast('Prêmio enviado!'); setPremio(null); }
    catch (e) { toast('Não deu: ' + (e as Error).message.slice(0, 120)); }
    setOcupado(false);
  };

  if (estado === 'jogando') {
    return (
      <div style={{ position: 'fixed', inset: 0, background: '#060b14', zIndex: 50 }}>
        <canvas ref={tela} style={{ width: '100%', height: '100%', touchAction: 'none', display: 'block' }} />
        <button onClick={() => setEstado('fim')} style={{ position: 'absolute', top: 'calc(14px + env(safe-area-inset-top))', left: '50%', transform: 'translateX(-50%)', color: '#9fb0c8', padding: '6px 14px', borderRadius: 14, background: 'rgba(255,255,255,.06)' }} className="pequeno">Parar</button>
      </div>
    );
  }

  return (
    <div className="tela sem-menu">
      <Topo titulo="Caça-Moedas" voltar={voltar} />
      <div className="cartao destaque" style={{ textAlign: 'center' }}>
        {estado === 'fim' && <><div className="pequeno suave">Fim de jogo</div><div style={{ fontSize: 40, fontWeight: 800 }}>{pontos}</div><div className="pequeno suave" style={{ marginBottom: 10 }}>pontos</div></>}
        {estado === 'menu' && <p style={{ marginTop: 0 }}>Arraste o dedo para mover o foguete. Pegue as moedas <b>{simbolo}</b>, as douradas valem 5x. Desvie dos <b style={{ color: 'var(--vermelho)' }}>RUGs</b> e das velas vermelhas. 10 moedas seguidas multiplicam os pontos.</p>}
        <div className="campo" style={{ textAlign: 'left' }}><label>Seu nome no placar</label><input className="entrada" maxLength={16} value={nome} onChange={(e) => { setNome(e.target.value); localStorage.setItem('jogo_nome', e.target.value); }} placeholder="Jogador" /></div>
        <button className="botao" onClick={() => { setPontos(0); setEstado('jogando'); }}><Icone n="fogo" t={20} /> {estado === 'fim' ? 'Jogar de novo' : 'Jogar'}</button>
      </div>

      <h2>Placar</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {!lista.length && <p className="pequeno suave">Ninguém jogou ainda neste aparelho.</p>}
        {lista.slice(0, 10).map((r, i) => (
          <div key={r.t} className="item" style={{ cursor: tokens.length ? 'pointer' : 'default' }} onClick={() => { if (tokens.length) { setPremio(r); setDest(r.carteira && r.carteira !== chaves.sol.endereco ? r.carteira : ''); } }}>
            <div style={{ width: 30, fontWeight: 800, color: i < 3 ? 'var(--ouro)' : 'var(--suave)' }}>{i + 1}º</div>
            <div className="meio"><div className="nome">{r.nome}</div><div className="sub">{new Date(r.t).toLocaleDateString('pt-BR')}</div></div>
            <b>{r.pontos}</b>
          </div>
        ))}
      </div>
      <div className="cartao pequeno">
        {tokens.length
          ? <>Toque em um jogador do placar para pagar um prêmio em <b>{tokens[0].simbolo}</b> direto na carteira dele. Prêmio do jogo é o jeito mais simples de espalhar a sua moeda para a comunidade.</>
          : <>Crie a sua moeda em <b>Meu token</b> e o jogo passa a usar o símbolo dela, com prêmios pagos na moeda.</>}
      </div>

      <Folha aberta={!!premio} fechar={() => setPremio(null)} titulo={`Prêmio para ${premio?.nome || ''}`}>
        <div className="campo"><label>Carteira Solana do jogador</label><input className="entrada" value={dest} onChange={(e) => setDest(e.target.value.trim())} placeholder="Cole o endereço dele" autoCapitalize="none" /></div>
        <div className="campo"><label>Quantidade de {tokens[0]?.simbolo}</label><input className="entrada" inputMode="decimal" value={qtd} onChange={(e) => setQtd(e.target.value)} /></div>
        <button className="botao" disabled={ocupado || dest.length < 32 || !(Number(qtd.replace(',', '.')) > 0)} onClick={pagar}>{ocupado ? <span className="carregando" /> : 'Pagar prêmio'}</button>
      </Folha>
    </div>
  );
}
