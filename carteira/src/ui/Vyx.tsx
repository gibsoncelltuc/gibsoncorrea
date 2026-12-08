import { useEffect, useRef, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Logo, Topo, Folha, Carregando, Interruptor, toast } from './comuns';
import { cacar, analisarUm, buscar, placar, usd, pct, type Analise, type Varredura, type Placar } from '../core/cacador';

const COR = { ENTRAR: 'var(--alta)', OBSERVAR: 'var(--ouro)', EVITAR: 'var(--vermelho)' } as const;
const ROTULO = { ENTRAR: 'ENTRAR', OBSERVAR: 'OBSERVAR', EVITAR: 'EVITAR' } as const;
const mil = (v: number) => (v >= 1e6 ? (v / 1e6).toFixed(1).replace('.', ',') + ' mi' : v >= 1e3 ? Math.round(v / 1e3) + ' mil' : String(Math.round(v)));

type Msg = { de: 'eu' | 'vyx'; txt: string; cartoes?: Analise[] };

export function Vyx() {
  const { voltar } = useApp();
  const [v, setV] = useState<Varredura | null>(null);
  const [carregando, setCarregando] = useState(false);
  const [aberta, setAberta] = useState<Analise | null>(null);
  const [filtro, setFiltro] = useState<'ENTRAR' | 'OBSERVAR' | 'todas'>('ENTRAR');
  const [auto, setAuto] = useState(false);
  const [msgs, setMsgs] = useState<Msg[]>([{ de: 'vyx', txt: 'Oi! Sou a Vyx, sua IA de memecoins. Eu vasculho 5 fontes ao vivo, dou nota de 0 a 100 em 6 critérios, checo se o contrato é seguro e te digo onde entrar, onde pôr o stop e onde realizar o lucro. Pergunte "melhores", "analisa BONK", "novas", "placar" ou cole o endereço de uma moeda.' }]);
  const [txt, setTxt] = useState('');
  const [aba, setAba] = useState<'cacada' | 'chat' | 'placar'>('cacada');
  const [pl, setPl] = useState<Placar | null>(null);
  const vistos = useRef(new Set<string>());
  const fim = useRef<HTMLDivElement>(null);

  const rodar = async (silencioso = false) => {
    setCarregando(true);
    try {
      const r = await cacar();
      if (silencioso) {
        const novas = r.analises.filter((a) => a.sinal === 'ENTRAR' && !vistos.current.has(a.par.mint));
        if (novas.length) {
          const t = `Nova entrada: ${novas.map((a) => `${a.par.simbolo} (nota ${a.nota})`).join(', ')}`;
          toast(t); navigator.vibrate?.([150, 80, 150]);
          if ('Notification' in window && Notification.permission === 'granted') new Notification('Vyx encontrou entrada', { body: t, icon: 'icone-192.png' });
        }
      }
      r.analises.filter((a) => a.sinal === 'ENTRAR').forEach((a) => vistos.current.add(a.par.mint));
      setV(r);
    } catch { toast('Sem conexão com as fontes agora'); }
    setCarregando(false);
  };
  useEffect(() => { rodar(); }, []);
  useEffect(() => {
    if (!auto) return;
    if ('Notification' in window && Notification.permission === 'default') Notification.requestPermission().catch(() => {});
    const t = setInterval(() => rodar(true), 120_000);
    return () => clearInterval(t);
  }, [auto]);
  useEffect(() => { if (aba === 'placar') placar().then(setPl).catch(() => setPl({ total: 0, positivos: 0, mediaPct: 0, itens: [] })); }, [aba]);
  useEffect(() => { fim.current?.scrollIntoView({ behavior: 'smooth' }); }, [msgs]);

  // ---------- Conversa ----------
  const responder = async (pergunta: string) => {
    const q = pergunta.trim(); if (!q) return;
    setMsgs((m) => [...m, { de: 'eu', txt: q }]); setTxt('');
    const diz = (txt: string, cartoes?: Analise[]) => setMsgs((m) => [...m, { de: 'vyx', txt, cartoes }]);
    const l = q.toLowerCase();
    try {
      const endereco = q.match(/[1-9A-HJ-NP-Za-km-z]{32,44}/)?.[0];
      if (endereco) {
        const a = await analisarUm(endereco);
        return a ? diz(resumo(a), [a]) : diz('Não achei essa moeda em nenhuma corretora da Solana.');
      }
      const r = v || (await cacar());
      if (!v) setV(r);
      if (/melhor|top|entrada|entrar|comprar|oportunidade|ca[cç]a/.test(l)) {
        const e = r.analises.filter((a) => a.sinal === 'ENTRAR').slice(0, 5);
        return e.length ? diz(`Agora tenho ${e.length} sinais de ENTRADA (de ${r.candidatas} moedas vasculhadas). A melhor é ${e[0].par.simbolo}, nota ${e[0].nota}: ${e[0].motivos.slice(0, 2).join('; ')}.`, e)
          : diz(`Vasculhei ${r.candidatas} moedas e nenhuma passou em todos os filtros agora. Melhor esperar: entrar sem sinal é como jogar no cassino.`, r.analises.filter((a) => a.sinal === 'OBSERVAR').slice(0, 3));
      }
      if (/nova|lan[cç]a|recente/.test(l)) {
        const n = [...r.analises].filter((a) => a.par.idadeH < 72).sort((a, b) => b.nota - a.nota).slice(0, 5);
        return diz(n.length ? `Moedas com menos de 3 dias que passaram nos filtros de liquidez e volume (cuidado: é a fase mais arriscada):` : 'Nenhuma moeda nova passou nos filtros agora.', n);
      }
      if (/segur|confi|sem golpe/.test(l)) {
        const s = r.analises.filter((a) => a.seg?.ok && (a.seg?.lpTravada || 0) >= 90).slice(0, 5);
        return diz(s.length ? 'Estas têm contrato sem perigos graves e liquidez travada (o criador não pode fugir com o dinheiro da pool):' : 'Nenhuma das melhores agora tem liquidez 90%+ travada.', s);
      }
      if (/placar|acert|resultado|desempenho/.test(l)) { setAba('placar'); return diz('Abri o placar: lá mostro cada sinal de entrada que dei e quanto a moeda subiu ou caiu desde então.'); }
      if (/golpe|rug|scam/.test(l)) return diz('Sinais de golpe que eu checo: dono pode criar moedas infinitas, dono pode congelar sua moeda, liquidez destravada, poucas carteiras com quase tudo, moeda com poucas horas de vida e "imitação" de outra moeda. Se aparecer ⚠️ no cartão, fuja.');
      if (/stop|perder|gerenci|risco/.test(l)) return diz('Regra de ouro: em memecoin, entre com no máximo 1% a 5% do seu dinheiro por moeda, sempre com stop (ponto de saída se cair). No plano de cada moeda eu calculo o stop pela volatilidade dela. Realize parte no alvo 1 e deixe o resto correr até o alvo 2.');
      const achadas = await buscar(q);
      if (achadas.length) {
        const a = await analisarUm(achadas[0].mint);
        if (a) return diz(resumo(a), [a]);
      }
      diz('Não entendi. Tente: "melhores", "novas", "seguras", "analisa WIF", "placar" ou cole o endereço da moeda.');
    } catch { diz('As fontes não responderam agora. Tente de novo em instantes.'); }
  };

  const lista = v?.analises.filter((a) => filtro === 'todas' || a.sinal === filtro) || [];
  const cont = (s: string) => v?.analises.filter((a) => a.sinal === s).length || 0;

  return (
    <div className="tela sem-menu">
      <Topo titulo="IA Vyx" voltar={voltar} direita={<button className="voltar" onClick={() => rodar()} aria-label="Caçar de novo">{carregando ? <span className="carregando" /> : <Icone n="busca" />}</button>} />
      <div className="chips">
        <button className={'chip' + (aba === 'cacada' ? ' ativo' : '')} onClick={() => setAba('cacada')}><Icone n="fogo" t={14} /> Caçada</button>
        <button className={'chip' + (aba === 'chat' ? ' ativo' : '')} onClick={() => setAba('chat')}><Icone n="robo" t={14} /> Conversar</button>
        <button className={'chip' + (aba === 'placar' ? ' ativo' : '')} onClick={() => setAba('placar')}>Placar de acertos</button>
      </div>

      {aba === 'cacada' && (
        <>
          <div className="cartao destaque">
            <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
              <Icone n="robo" cor={auto ? 'var(--acento-texto)' : 'var(--suave)'} />
              <div style={{ flex: 1 }}><b>Caçar sozinha</b><div className="pequeno suave">Revarre tudo a cada 2 minutos e avisa quando surgir uma ENTRADA nova.</div></div>
              <Interruptor ligado={auto} mudar={setAuto} />
            </div>
            {v && <div className="pequeno suave" style={{ marginTop: 8 }}>{v.candidatas} moedas vasculhadas · {v.analises.length} passaram nos filtros mínimos · {new Date(v.t).toLocaleTimeString('pt-BR')}</div>}
          </div>
          <div className="chips">
            <button className={'chip' + (filtro === 'ENTRAR' ? ' ativo' : '')} onClick={() => setFiltro('ENTRAR')}>Entrar ({cont('ENTRAR')})</button>
            <button className={'chip' + (filtro === 'OBSERVAR' ? ' ativo' : '')} onClick={() => setFiltro('OBSERVAR')}>Observar ({cont('OBSERVAR')})</button>
            <button className={'chip' + (filtro === 'todas' ? ' ativo' : '')} onClick={() => setFiltro('todas')}>Todas</button>
          </div>
          {!v && <Carregando texto="Vasculhando DexScreener, GeckoTerminal, Jupiter e RugCheck…" />}
          {v && !lista.length && <div className="cartao suave">Nada nesta categoria agora. A Vyx só dá ENTRAR quando tendência, fluxo, volume, liquidez, idade e segurança batem juntos.</div>}
          {lista.length > 0 && <div className="cartao" style={{ padding: '4px 14px' }}>{lista.map((a) => <Linha key={a.par.mint} a={a} abrir={() => setAberta(a)} />)}</div>}
        </>
      )}

      {aba === 'chat' && (
        <>
          <div>
            {msgs.map((m, i) => (
              <div key={i} style={{ display: 'flex', justifyContent: m.de === 'eu' ? 'flex-end' : 'flex-start', marginBottom: 10 }}>
                <div style={{ maxWidth: '88%', background: m.de === 'eu' ? 'var(--acento-fundo)' : 'var(--cartao)', color: m.de === 'eu' ? '#fff' : 'inherit', padding: '10px 14px', borderRadius: 16, fontSize: 15, lineHeight: 1.4 }}>
                  {m.txt}
                  {m.cartoes?.map((a) => <div key={a.par.mint} style={{ marginTop: 8, background: 'var(--fundo)', borderRadius: 12, padding: '2px 10px' }}><Linha a={a} abrir={() => setAberta(a)} /></div>)}
                </div>
              </div>
            ))}
            <div ref={fim} />
          </div>
          <div className="chips">{['melhores', 'novas', 'seguras', 'analisa BONK', 'como não perder?'].map((x) => <button key={x} className="chip" onClick={() => responder(x)}>{x}</button>)}</div>
          <div style={{ display: 'flex', gap: 8 }}>
            <input className="entrada" value={txt} onChange={(e) => setTxt(e.target.value)} onKeyDown={(e) => e.key === 'Enter' && responder(txt)} placeholder="Pergunte ou cole o endereço da moeda" />
            <button className="botao" style={{ width: 64 }} onClick={() => responder(txt)} aria-label="Enviar"><Icone n="enviar" /></button>
          </div>
        </>
      )}

      {aba === 'placar' && (
        <>
          {!pl && <Carregando />}
          {pl && !pl.total && <div className="cartao suave">Ainda não há sinais com mais de 1 hora. Cada ENTRADA que a Vyx der fica gravada com o preço daquele momento, e aqui aparece se a moeda subiu ou caiu depois. Sem maquiagem.</div>}
          {pl && pl.total > 0 && (
            <>
              <div className={'cartao ' + (pl.mediaPct >= 0 ? 'ok' : 'perigo')}>
                <div className="pequeno suave">Desde o sinal de entrada</div>
                <div style={{ fontSize: 26, fontWeight: 800 }}>{pl.positivos} de {pl.total} subiram</div>
                <div className="pequeno">Resultado médio: <b className={pl.mediaPct >= 0 ? 'alta' : 'vermelho'}>{pct(pl.mediaPct)}</b> (sem stop nem alvo; só preço de agora ÷ preço do sinal)</div>
              </div>
              <div className="cartao" style={{ padding: '4px 14px' }}>
                {pl.itens.map((i) => (
                  <div key={i.mint + i.t} className="linha-info"><span><b>{i.simbolo}</b> <span className="suave pequeno">{new Date(i.t).toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' })} · nota {i.nota}</span></span><span className={i.resultado >= 0 ? 'alta' : 'vermelho'}>{pct(i.resultado)}</span></div>
                ))}
              </div>
            </>
          )}
        </>
      )}

      <p className="pequeno suave centro" style={{ marginTop: 16 }}>A Vyx analisa números ao vivo; não adivinha o futuro. Memecoin pode ir a zero. Use stop e arrisque só o que aceita perder.</p>
      <Detalhe a={aberta} fechar={() => setAberta(null)} />
    </div>
  );
}

function resumo(a: Analise) {
  const s = a.sinal === 'ENTRAR' ? 'é ENTRADA' : a.sinal === 'OBSERVAR' ? 'é para OBSERVAR' : 'é para EVITAR';
  return `${a.par.simbolo}: nota ${a.nota}/100, ${s}. ${a.motivos.slice(0, 2).join('; ')}${a.riscos.length ? '. Riscos: ' + a.riscos.slice(0, 2).join('; ') : ''}.`;
}

function Linha({ a, abrir }: { a: Analise; abrir: () => void }) {
  return (
    <button className="item" onClick={abrir}>
      <Logo simbolo={a.par.simbolo} img={a.par.icone} t={40} />
      <div className="meio">
        <div className="nome">{a.par.simbolo} <span style={{ color: COR[a.sinal], fontSize: 12, fontWeight: 800 }}>· {ROTULO[a.sinal]}</span></div>
        <div className="sub">1h {pct(a.par.muda.h1)} · liq. US$ {mil(a.par.liquidez)} · {a.riscos.some((r) => r.startsWith('⚠️')) ? '⚠️ risco' : a.motivos[0] || ''}</div>
      </div>
      <div style={{ width: 46, height: 46, borderRadius: 23, border: `3px solid ${COR[a.sinal]}`, display: 'grid', placeItems: 'center', fontWeight: 800 }}>{a.nota}</div>
    </button>
  );
}

function Detalhe({ a, fechar }: { a: Analise | null; fechar: () => void }) {
  const { abrir } = useApp();
  if (!a) return <Folha aberta={false} fechar={fechar}><div /></Folha>;
  const p = a.plano;
  return (
    <Folha aberta={!!a} fechar={fechar} titulo={`${a.par.simbolo} · nota ${a.nota}/100`}>
      <div style={{ color: COR[a.sinal], fontWeight: 800, fontSize: 20, marginBottom: 6 }}>{a.sinal === 'ENTRAR' ? 'SINAL DE ENTRADA' : a.sinal === 'OBSERVAR' ? (p?.tipo === 'recuo' ? 'OBSERVAR: esperar recuo' : 'OBSERVAR') : 'EVITAR'}</div>
      <div className="pequeno suave">{a.par.nome} · {usd(a.par.preco)} · {a.par.dex} · achada em: {a.par.fontes.join(', ') || 'busca'}</div>
      <div style={{ margin: '12px 0' }}>
        {a.criterios.map((c) => (
          <div key={c.nome} style={{ marginBottom: 8 }}>
            <div className="pequeno" style={{ display: 'flex', justifyContent: 'space-between' }}><b>{c.nome}</b><span>{c.pontos}/{c.max}</span></div>
            <div style={{ height: 6, background: 'var(--cartao2)', borderRadius: 3 }}><div style={{ width: `${(c.pontos / c.max) * 100}%`, height: 6, borderRadius: 3, background: c.pontos / c.max > 0.6 ? 'var(--alta)' : c.pontos / c.max > 0.3 ? 'var(--ouro)' : 'var(--vermelho)' }} /></div>
            <div className="pequeno suave">{c.txt}</div>
          </div>
        ))}
      </div>
      {a.motivos.length > 0 && <div className="cartao ok pequeno"><b>A favor:</b><ul style={{ margin: '4px 0 0', paddingLeft: 18 }}>{a.motivos.map((m) => <li key={m}>{m}</li>)}</ul></div>}
      {a.riscos.length > 0 && <div className="cartao perigo pequeno"><b>Riscos:</b><ul style={{ margin: '4px 0 0', paddingLeft: 18 }}>{a.riscos.map((m) => <li key={m}>{m}</li>)}</ul></div>}
      {p && (
        <div className="cartao destaque">
          <b>Plano de operação</b>
          <div className="linha-info"><span className="suave">{p.tipo === 'agora' ? 'Entrada (preço atual)' : 'Entrada no recuo'}</span><b>{usd(p.entrada)}</b></div>
          <div className="linha-info"><span className="suave">Stop (sair se cair)</span><b className="vermelho">{usd(p.stop)}</b></div>
          <div className="linha-info"><span className="suave">Alvo 1 (realizar metade)</span><b className="alta">{usd(p.alvo1)}</b></div>
          <div className="linha-info"><span className="suave">Alvo 2</span><b className="alta">{usd(p.alvo2)}</b></div>
          <div className="pequeno suave" style={{ marginTop: 6 }}>{p.risco}</div>
        </div>
      )}
      {a.sinal !== 'EVITAR' && <button className="botao" onClick={() => { fechar(); abrir('trocar', { comprar: a.par.mint, limite: p?.tipo === 'recuo' ? p.entrada : undefined }); }}>{p?.tipo === 'recuo' ? 'Criar ordem no preço de recuo' : 'Comprar agora'}</button>}
      <a className="botao secundario" style={{ marginTop: 8, textDecoration: 'none' }} href={a.par.url} target="_blank" rel="noreferrer">Ver gráfico na DexScreener</a>
    </Folha>
  );
}
