import { useEffect, useReducer, useState } from 'react';
import { Keypair } from '@solana/web3.js';
import { useApp } from './contexto';
import { Icone, Topo, Folha, Interruptor, toast } from './comuns';
import { Motor } from '../core/motorScalp';
import { executorReal } from '../core/scalpReal';
import { ESTILOS, valorVenda, fluxo, type Moeda, type Config, type Temperatura } from '../core/scalp';

const TEMP: Record<Temperatura, string> = { quente: '🔥', morno: '🌤', frio: '🧊' };

// um motor só para o app inteiro (continua rodando ao trocar de tela)
let motor: Motor | null = null;
const CH = 'scalp_estado', CHC = 'scalp_config';
function pegarMotor() {
  if (!motor) {
    let salvo: any = null; try { salvo = JSON.parse(localStorage.getItem(CH) || 'null'); } catch { /* */ }
    let cfg: Partial<Config> = {}; try { cfg = JSON.parse(localStorage.getItem(CHC) || '{}'); } catch { /* */ }
    motor = new Motor({ contas: salvo?.contas, config: { ...cfg, real: false } });
    if (salvo?.inicio) motor.inicio = salvo.inicio;
    setInterval(() => { if (motor) localStorage.setItem(CH, JSON.stringify({ inicio: motor.inicio, contas: motor.contas })); }, 15000);
  }
  return motor;
}

const usd = (v: number) => (v < 0 ? '−' : '') + 'US$ ' + Math.abs(v).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const pc = (v: number) => (v >= 0 ? '+' : '') + (v * 100).toFixed(1).replace('.', ',') + '%';
const idade = (m: Moeda) => { const min = (Date.now() - m.nasceu) / 60000; return !m.nasceu ? '?' : min < 1 ? Math.round(min * 60) + ' s' : Math.round(min) + ' min'; };
const corNota = (n: number) => (n >= 70 ? 'var(--alta)' : n >= 55 ? 'var(--ouro)' : 'var(--vermelho)');

export function Scalp() {
  const { voltar, chaves, confirmar } = useApp();
  const M = pegarMotor();
  const [, tic] = useReducer((x: number) => x + 1, 0);
  const [ver, setVer] = useState<Moeda | null>(null);
  const [ajustes, setAjustes] = useState(false);
  const [guia, setGuia] = useState(false);
  const [aba, setAba] = useState<'radar' | 'ops' | 'feed'>('radar');
  useEffect(() => { const t = setInterval(tic, 1500); return () => clearInterval(t); }, []);
  const [temp, setTemp] = useState<Temperatura | ''>('');

  const placar = M.placar().filter((p) => !p.real || M.cfg.real || p.ops);
  const abertas = M.contas.flatMap((c) => c.abertas.map((p) => ({ p, c })));
  const comFluxo = M.vigiadas().filter((m) => m.analisada).map((m) => ({ m, fx: fluxo(m) }));
  const conta = (t: Temperatura) => comFluxo.filter((x) => x.fx.temp === t).length;
  const radar = comFluxo.filter((x) => !temp || x.fx.temp === temp).sort((a, b) => (b.m.estado === 'aprovada' ? 1 : 0) - (a.m.estado === 'aprovada' ? 1 : 0) || (temp ? b.fx.volSol - a.fx.volSol : b.m.nota - a.m.nota)).slice(0, 25);
  const fechadas = M.contas.flatMap((c) => c.fechadas).sort((a, b) => b.t1 - a.t1).slice(0, 40);
  const mudarCfg = (c: Partial<Config>) => { M.definir(c); const { real: _r, ...resto } = M.cfg; localStorage.setItem(CHC, JSON.stringify(resto)); tic(); };

  const ligarReal = async (v: boolean) => {
    if (!v) { mudarCfg({ real: false }); toast('Modo real desligado'); return; }
    const ok = await confirmar(`Operar com dinheiro DE VERDADE? Cada operação usa ${M.cfg.tamanhoSol} SOL da sua carteira Solana, no estilo ${ESTILOS.find((e) => e.id === M.cfg.estiloReal)?.nome}. Para sozinho se perder ${M.cfg.perdaMaxDiaSol} SOL no dia. Memecoins podem ir a zero em segundos.`);
    if (!ok) return;
    const dono = Keypair.fromSeed(chaves.sol.priv);
    (M as any).o.executor = executorReal(dono);
    M.retomarReal();
    mudarCfg({ real: true });
    toast('Modo real ligado');
  };

  return (
    <div className="tela sem-menu">
      <Topo titulo="Vyx Scalp" voltar={voltar} direita={<button className="voltar" onClick={() => setAjustes(true)} aria-label="Ajustes"><Icone n="engrenagem" /></button>} />
      <div className="cartao destaque">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
          <div>
            <div style={{ fontWeight: 800, fontSize: 18 }}>{M.ligado ? 'Trabalhando' : 'Desligado'}</div>
            <div className="pequeno suave">{M.ligado ? `${M.conectadoRede ? '● rede ao vivo' : '○ conectando à rede'} · ${Math.round(M.negociosPorSeg)} negócios/s · SOL ${usd(M.solUsd)}` : 'Caça memecoins recém-lançadas e faz scalp rápido'}</div>
          </div>
          <Interruptor ligado={M.ligado} mudar={(v) => { if (v) M.iniciar(); else M.parar(); tic(); }} />
        </div>
        {M.ligado && (
          <div style={{ display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 6, marginTop: 10, textAlign: 'center' }}>
            {[['Radar', M.cont.novas, 'novas'], ['Analista', M.cont.analisadas, 'analisadas'], ['Aprovou', M.cont.aprovadas, ''], ['Barrou', M.cont.reprovadas, '']].map(([t, n]) => (
              <div key={t as string}><div style={{ fontWeight: 800, fontSize: 18 }}>{n}</div><div className="pequeno suave">{t}</div></div>
            ))}
          </div>
        )}
        <div className="pequeno suave" style={{ marginTop: 8 }}>
          {M.cfg.real ? <b className="vermelho">MODO REAL LIGADO{M.pausaReal() ? ` — pausado: ${M.pausaReal()}` : ''}. </b> : 'Conta demo: dinheiro de mentira, preço e custos de verdade. '}
          No app só roda com a tela aberta; para 24 h por dia use o servidor (<button style={{ color: 'var(--acento-texto)', fontWeight: 600, fontSize: 13 }} onClick={() => setGuia(true)}>como</button>).
        </div>
      </div>

      {M.hype && (
        <>
          <h2>Memecoins em alta</h2>
          <div className="cartao" style={{ padding: 12 }}>
            <div className="pequeno suave" style={{ marginBottom: 6 }}>Lido às {new Date(M.hype.t).toLocaleTimeString('pt-BR').slice(0, 5)}, renova a cada 30 min · {(['quente', 'morno', 'frio'] as Temperatura[]).map((t) => `${M.hype!.moedas.filter((h) => h.temp === t).length} ${t === 'frio' ? 'frias' : t === 'morno' ? 'mornas' : 'quentes'}`).join(' · ')}</div>
            {M.hype.moedas.filter((h) => h.temp !== 'frio').slice(0, 12).map((h) => (
              <div key={h.mint} className="linha-info">
                <span>{TEMP[h.temp]} <b>{h.simbolo}</b> <span className="pequeno suave">{h.radar ? 'no radar' : h.motivo}</span></span>
                <span className="pequeno" style={{ textAlign: 'right' }}>{h.vol1h >= 1e6 ? `US$ ${(h.vol1h / 1e6).toFixed(1).replace('.', ',')} mi` : `US$ ${Math.round(h.vol1h / 1e3)} mil`}/h · <span className={h.var1h >= 0 ? 'alta' : 'vermelho'}>{h.var1h >= 0 ? '+' : ''}{h.var1h.toFixed(0)}%</span></span>
              </div>
            ))}
            {!M.hype.moedas.some((h) => h.temp !== 'frio') && <div className="pequeno suave">Mercado parado: nenhuma memecoin quente ou morna agora.</div>}
          </div>
        </>
      )}

      <h2>Placar por estilo</h2>
      {placar.map((p) => (
        <div key={p.estilo} className="cartao" style={{ padding: 12 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between' }}>
            <b>{p.nome}{p.real ? ' (real)' : ''}</b>
            <b className={p.lucroUsd >= 0 ? 'alta' : 'vermelho'}>{p.lucroUsd > 0 ? '+' : ''}{usd(p.lucroUsd)}</b>
          </div>
          <div className="pequeno suave">{p.ops} operações · acerto {p.ops ? Math.round(p.ganhos / p.ops * 100) : 0}% · {p.abertas} abertas · {ESTILOS.find((e) => e.id === p.estilo)?.desc || `estilo ${ESTILOS.find((e) => e.id === M.cfg.estiloReal)?.nome}`}</div>
        </div>
      ))}

      {abertas.length > 0 && <h2>Abertas agora</h2>}
      {abertas.map(({ p }) => {
        const m = M.moedas.get(p.mint);
        const res = m ? valorVenda(m, p.tokens, M.solUsd) / p.solIn - 1 : 0;
        return (
          <div key={p.mint + p.estilo + (p.real ? 'r' : '')} className="cartao" style={{ padding: 12, display: 'flex', justifyContent: 'space-between' }}>
            <div><b>{p.simbolo}</b> <span className="pequeno suave">{ESTILOS.find((e) => e.id === p.estilo)?.nome}{p.real ? ' · REAL' : ''} · {Math.round((Date.now() - p.t0) / 1000)} s</span></div>
            <b className={res >= 0 ? 'alta' : 'vermelho'}>{pc(res)}</b>
          </div>
        );
      })}

      <div className="chips" style={{ margin: '14px 0 8px' }}>
        <button className={'chip' + (aba === 'radar' ? ' ativo' : '')} onClick={() => setAba('radar')}>Radar</button>
        <button className={'chip' + (aba === 'ops' ? ' ativo' : '')} onClick={() => setAba('ops')}>Operações</button>
        <button className={'chip' + (aba === 'feed' ? ' ativo' : '')} onClick={() => setAba('feed')}>Ao vivo</button>
      </div>

      {aba === 'radar' && M.ligado && <div className="chips" style={{ marginBottom: 8 }}>
        <button className={'chip' + (!temp ? ' ativo' : '')} onClick={() => setTemp('')}>Todas {comFluxo.length}</button>
        {(['quente', 'morno', 'frio'] as const).map((t) => <button key={t} className={'chip' + (temp === t ? ' ativo' : '')} onClick={() => setTemp(t)}>{TEMP[t]} {t} {conta(t)}</button>)}
      </div>}
      {aba === 'radar' && (!M.ligado ? <div className="suave pequeno">Ligue para começar a varredura.</div> : !radar.length ? <div className="suave pequeno">{comFluxo.length ? `Nenhuma moeda ${temp === 'quente' ? 'quente' : temp === 'morno' ? 'morna' : 'fria'} agora.` : <><span className="carregando" /> Analisando os lançamentos…</>}</div> : radar.map(({ m, fx }) => (
        <button key={m.mint} className="cartao" style={{ width: '100%', textAlign: 'left', padding: 12, display: 'flex', gap: 10, alignItems: 'center' }} onClick={() => setVer(m)}>
          <div style={{ width: 42, height: 42, borderRadius: 12, display: 'grid', placeItems: 'center', fontWeight: 800, border: `2px solid ${corNota(m.nota)}`, color: corNota(m.nota) }}>{m.nota}</div>
          <div style={{ flex: 1, minWidth: 0 }}>
            <div style={{ display: 'flex', justifyContent: 'space-between' }}><b style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{m.simbolo && m.simbolo !== '?' ? m.simbolo : m.mint.slice(0, 6) + '…'}</b><span className="pequeno suave">{idade(m)}</span></div>
            <div className="pequeno suave" style={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>{TEMP[fx.temp]} {fx.volSol.toFixed(1)} SOL/min · {m.estado === 'aprovada' ? 'aprovada' : 'barrada: ' + (m.motivo || '')} · {m.mcapSol > 0 ? usd(m.mcapSol * M.solUsd).replace(',00', '') : 'sem preço ainda'}</div>
          </div>
        </button>
      )))}

      {aba === 'ops' && (!fechadas.length ? <div className="suave pequeno">Nenhuma operação ainda. O operador só entra quando a moeda passa por todas as etapas: dados ao vivo, análise do projeto, temperatura, sinal e custo.</div> : fechadas.map((f, i) => (
        <div key={i} className="linha-info">
          <span>{new Date(f.t1).toLocaleTimeString('pt-BR').slice(0, 5)} · <b>{f.simbolo}</b> <span className="suave pequeno">{ESTILOS.find((e) => e.id === f.estilo)?.nome}{f.real ? ' REAL' : ''} · {f.motivo} · {Math.round((f.t1 - f.t0) / 1000)} s</span></span>
          <span className={f.lucroSol >= 0 ? 'alta' : 'vermelho'} style={{ whiteSpace: 'nowrap', paddingLeft: 8 }}>{f.lucroUsd >= 0 ? '+' : ''}{usd(f.lucroUsd)}</span>
        </div>
      )))}

      {aba === 'feed' && M.eventos.slice(0, 40).map((e, i) => (
        <div key={i} className="pequeno" style={{ padding: '6px 0', borderBottom: '1px solid var(--linha-fina)' }}>
          <span className="suave">{new Date(e.t).toLocaleTimeString('pt-BR')}</span>{' '}
          <span className={e.tipo === 'entrou' || e.tipo === 'aprovada' ? 'alta' : e.tipo === 'reprovada' || e.tipo === 'erro' ? 'vermelho' : ''}>{e.txt}</span>
        </div>
      ))}

      <Folha aberta={!!ver} fechar={() => setVer(null)} titulo={ver ? `${ver.simbolo} · nota ${ver.nota}` : ''}>
        {ver && (
          <div>
            <div className="pequeno suave" style={{ marginBottom: 8 }}>{ver.nome} · {idade(ver)} de vida · valor {usd(ver.mcapSol * M.solUsd)} · achada por: {ver.fonte}</div>
            {(() => { const fx = fluxo(ver); return <div className="cartao pequeno" style={{ margin: '0 0 8px' }}>Mercado {TEMP[fx.temp]} <b>{fx.temp}</b>: {fx.negocios} negócios, {fx.volSol.toFixed(1)} SOL e {fx.compradores} compradores no último minuto · pressão {fx.ofi >= 0 ? 'compradora' : 'vendedora'} {Math.abs(fx.ofi * 100).toFixed(0)}%{ver.veto ? <><br /><span className="suave">Operador não entrou: {ver.veto}</span></> : null}</div>; })()}
            {ver.checagens.map((c) => (
              <div key={c.nome} className="linha-info">
                <span><span style={{ color: c.ok === null ? 'var(--suave)' : c.ok ? 'var(--alta)' : 'var(--vermelho)' }}>{c.ok === null ? '•' : c.ok ? '✓' : '✗'}</span> {c.nome}</span>
                <span className="pequeno" style={{ textAlign: 'right', maxWidth: '60%' }}>{c.txt}</span>
              </div>
            ))}
            {ver.projeto?.descricao && <p className="pequeno suave">“{ver.projeto.descricao}”</p>}
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8, marginTop: 10 }}>
              {[['pump.fun', `https://pump.fun/coin/${ver.mint}`], ['DexScreener', ver.urlDex || `https://dexscreener.com/solana/${ver.mint}`], ['X', ver.projeto?.twitter], ['Telegram', ver.projeto?.telegram], ['Site', ver.projeto?.site], ['RugCheck', `https://rugcheck.xyz/tokens/${ver.mint}`]].filter(([, u]) => u).map(([n, u]) => (
                <a key={n} className="botao secundario" style={{ margin: 0, minHeight: 42, fontSize: 15, textDecoration: 'none' }} href={u} target="_blank" rel="noreferrer">{n}</a>
              ))}
            </div>
          </div>
        )}
      </Folha>

      <Folha aberta={ajustes} fechar={() => setAjustes(false)} titulo="Ajustes do scalp">
        <div className="campo"><label>Tamanho de cada operação</label>
          <div className="chips">{[0.05, 0.1, 0.25, 0.5].map((v) => <button key={v} className={'chip' + (M.cfg.tamanhoSol === v ? ' ativo' : '')} onClick={() => mudarCfg({ tamanhoSol: v })}>{v} SOL · {usd(v * M.solUsd).replace(',00', '')}</button>)}</div>
        </div>
        <div className="campo"><label>Operações abertas ao mesmo tempo (por estilo)</label>
          <div className="chips">{[1, 2, 3, 5].map((v) => <button key={v} className={'chip' + (M.cfg.maxAbertas === v ? ' ativo' : '')} onClick={() => mudarCfg({ maxAbertas: v })}>{v}</button>)}</div>
        </div>
        <h3>Dinheiro de verdade</h3>
        <p className="pequeno suave">Use primeiro a conta demo por alguns dias e veja no placar qual estilo ganha. Só então ligue o modo real no estilo vencedor, com pouco dinheiro.</p>
        <div className="campo"><label>Estilo no modo real</label>
          <div className="chips">{ESTILOS.map((e) => <button key={e.id} className={'chip' + (M.cfg.estiloReal === e.id ? ' ativo' : '')} onClick={() => mudarCfg({ estiloReal: e.id })}>{e.nome}</button>)}</div>
        </div>
        <div className="campo"><label>Parar sozinho se perder no dia</label>
          <div className="chips">{[0.1, 0.3, 0.5, 1].map((v) => <button key={v} className={'chip' + (M.cfg.perdaMaxDiaSol === v ? ' ativo' : '')} onClick={() => mudarCfg({ perdaMaxDiaSol: v })}>{v} SOL</button>)}</div>
        </div>
        <div className="linha-info" style={{ alignItems: 'center' }}><b>Operar de verdade</b><Interruptor ligado={M.cfg.real} mudar={ligarReal} /></div>
        <button className="botao secundario" onClick={async () => { if (await confirmar('Zerar o placar das contas demo?')) { M.contas.forEach((c) => { if (c.estilo !== 'real') { c.saldoSol = c.inicialSol; c.abertas = []; c.fechadas = []; } }); localStorage.setItem(CH, JSON.stringify({ inicio: Date.now(), contas: M.contas })); M.inicio = Date.now(); tic(); } }}>Zerar placar demo</button>
      </Folha>

      <Folha aberta={guia} fechar={() => setGuia(false)} titulo="Rodar 24 horas por dia">
        <p className="pequeno">Celular dorme e o navegador pausa abas. Para o scalp não parar, rode o mesmo robô num servidor grátis:</p>
        <ol className="passos">
          <li>Crie uma conta no <b>Oracle Cloud Always Free</b> (servidor Linux grátis para sempre) ou use um computador que fica ligado.</li>
          <li>No servidor: <code>git clone</code> do projeto, <code>cd carteira && npm install</code>.</li>
          <li>Demo: <code>npx tsx servidor/scalp24h.mts</code>. Ele grava <code>dados-scalp/RELATORIO_SCALP.md</code> a cada minuto.</li>
          <li>Real (depois de testar): crie uma carteira só para o robô, mande pouco SOL e rode com <code>REAL=1 CHAVE=…</code>. A chave fica só no servidor.</li>
          <li>Para não parar nunca: <code>npx pm2 start "npx tsx servidor/scalp24h.mts" --name scalp</code>.</li>
        </ol>
      </Folha>
    </div>
  );
}
