import { useEffect, useRef, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Interruptor, toast } from './comuns';
import { TOKENS, procurar, montar, executar, diario, anotar, esperarAte, type Chance, type Registro } from '../core/arbsol';

const pct = (v: number) => `${v >= 0 ? '+' : ''}${v.toFixed(3).replace('.', ',')}%`;
const us = (v: number) => `${v < 0 ? '−' : '+'}US$ ${Math.abs(v).toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 4 })}`;
const MAX_POR_HORA = 20;

export function RoboSolana() {
  const { chaves, posicoes, dolar, confirmar, carregar } = useApp();
  const [valor, setValor] = useState(localStorage.getItem('arbsol_valor') || '50');
  const [minimo, setMinimo] = useState(localStorage.getItem('arbsol_min') || '0,05');
  const [vigiando, setVigiando] = useState(false);
  const [auto, setAuto] = useState(false);
  const [ultimas, setUltimas] = useState<Record<string, Chance | null>>({});
  const [executando, setExecutando] = useState(false);
  const [registros, setRegistros] = useState<Registro[]>(diario());
  const [voltas, setVoltas] = useState(0);
  const idx = useRef(0);
  const autoRef = useRef(auto); autoRef.current = auto;
  const ocupado = useRef(false);
  const falhasSeguidas = useRef(0);

  const v = Number(valor.replace(',', '.')) || 0;
  const lucroMin = Number(minimo.replace(',', '.')) || 0;
  const usdc = posicoes?.find((p) => p.moeda.chave === 'sol:USDC')?.qtd ?? 0;
  const sol = posicoes?.find((p) => p.moeda.chave === 'sol:SOL')?.qtd ?? 0;
  const semSaldo = usdc < v || sol < 0.003;
  const lista = TOKENS.map((t) => ultimas[t.simbolo]).filter(Boolean) as Chance[];
  const melhor = [...lista].sort((a, b) => b.lucro - a.lucro)[0];

  useEffect(() => { localStorage.setItem('arbsol_valor', valor); localStorage.setItem('arbsol_min', minimo); }, [valor, minimo]);

  const tentar = async (ch: Chance, automatico: boolean) => {
    if (ocupado.current) return;
    const hora = registros.filter((r) => Date.now() - r.t < 3_600_000).length;
    if (automatico && hora >= MAX_POR_HORA) { setAuto(false); toast('Limite de 20 tentativas por hora. Modo automático desligado.'); return; }
    ocupado.current = true; setExecutando(true);
    try {
      const m = await montar(ch, chaves.sol.endereco, lucroMin);
      const r = await executar(m, chaves.sol.priv);
      const reg: Registro = { t: Date.now(), token: ch.token.simbolo, compra: ch.compraDex, venda: ch.vendeDex, lucro: r.ok ? ch.lucro : 0, ok: r.ok, motivo: r.motivo, assinatura: r.assinatura };
      anotar(reg); setRegistros(diario());
      if (r.ok) { falhasSeguidas.current = 0; toast(`Lucro garantido: ${us(ch.lucro)} em ${ch.token.simbolo}`); navigator.vibrate?.([100, 50, 100]); carregar(); }
      else {
        toast(r.motivo || 'Não executou');
        if (r.assinatura) falhasSeguidas.current++; // só conta quando pagou taxa de rede
        if (falhasSeguidas.current >= 3) { setAuto(false); toast('3 recusas seguidas na rede. Modo automático pausado.'); }
      }
    } catch (e) {
      const msg = (e as Error).message;
      const motivo = /owned by .* instead of the user/i.test(msg) ? 'Sua conta de USDC não pertence a esta carteira (alterada na rede). Operação bloqueada.'
        : /Sem lucro/.test(msg) ? 'O lucro sumiu antes de montar. Nada foi enviado.'
        : 'Não deu para montar a operação agora. Nada foi enviado.';
      anotar({ t: Date.now(), token: ch.token.simbolo, compra: ch.compraDex, venda: ch.vendeDex, lucro: 0, ok: false, motivo }); setRegistros(diario());
      toast(motivo);
    } finally { ocupado.current = false; setExecutando(false); }
  };

  // Vigia: um token por vez, a cada 4 s (respeita o limite de consultas da Jupiter).
  useEffect(() => {
    if (!vigiando || v <= 0) return;
    (window as unknown as { __roboVigia?: boolean }).__roboVigia = true;
    let vivo = true;
    const passo = async () => {
      const tk = TOKENS[idx.current++ % TOKENS.length];
      const ch = await procurar(tk, v);
      if (!vivo) return;
      setUltimas((u) => ({ ...u, [tk.simbolo]: ch }));
      setVoltas((n) => n + 1);
      if (ch && ch.lucro >= lucroMin && autoRef.current && !semSaldo) tentar(ch, true);
    };
    passo();
    const t = setInterval(passo, 4000);
    return () => { vivo = false; clearInterval(t); (window as unknown as { __roboVigia?: boolean }).__roboVigia = false; };
  }, [vigiando, v, lucroMin, semSaldo]);

  const ligarAuto = async (x: boolean) => {
    if (!x) return setAuto(false);
    if (semSaldo) return toast(`Precisa de pelo menos US$ ${v} em USDC (Solana) e 0,003 SOL para as taxas.`);
    if (await confirmar(`Ligar compra e venda automáticas com até US$ ${v} por operação`)) { setAuto(true); setVigiando(true); }
  };

  const lucroTotal = registros.filter((r) => r.ok).reduce((s, r) => s + r.lucro, 0);
  const taxasPagas = registros.filter((r) => !r.ok && r.assinatura).length;

  return (
    <>
      <div className="cartao ok pequeno">
        <b>Como ele protege seu dinheiro:</b> compra numa corretora da Solana e vende na outra <b>na mesma transação</b>. A venda exige receber, no mínimo, o que você gastou + taxa de rede + o lucro mínimo. Se o preço mudar e não der, a rede cancela tudo e o dinheiro não sai. Antes de enviar, o robô ainda simula de graça.
      </div>

      <div className="cartao destaque">
        <div style={{ display: 'flex', gap: 10 }}>
          <div className="campo" style={{ flex: 1, marginBottom: 0 }}><label>Por operação (USDC)</label><input className="entrada" inputMode="decimal" value={valor} onChange={(e) => setValor(e.target.value)} /></div>
          <div className="campo" style={{ flex: 1, marginBottom: 0 }}><label>Lucro mínimo (US$)</label><input className="entrada" inputMode="decimal" value={minimo} onChange={(e) => setMinimo(e.target.value)} /></div>
        </div>
        <div className="pequeno suave" style={{ marginTop: 8 }}>Na carteira: {usdc.toLocaleString('pt-BR', { maximumFractionDigits: 2 })} USDC · {sol.toLocaleString('pt-BR', { maximumFractionDigits: 4 })} SOL{semSaldo && <span className="vermelho"> · precisa de USDC (Solana) e 0,003 SOL para operar</span>}</div>
      </div>

      <div className="cartao">
        <div style={{ display: 'flex', alignItems: 'center', gap: 12, marginBottom: 12 }}>
          <Icone n="busca" cor={vigiando ? 'var(--acento-texto)' : 'var(--suave)'} />
          <div style={{ flex: 1 }}><b>Procurar oportunidades</b><div className="pequeno suave">{TOKENS.length} moedas × 7 corretoras da Solana, uma moeda a cada 4 s</div></div>
          <Interruptor ligado={vigiando} mudar={(x) => { setVigiando(x); if (!x) setAuto(false); }} />
        </div>
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icone n="robo" cor={auto ? 'var(--acento-texto)' : 'var(--suave)'} />
          <div style={{ flex: 1 }}><b>Executar sozinho {auto && <span className="alta pequeno">· ligado</span>}</b><div className="pequeno suave">Quando o lucro passar de US$ {lucroMin.toLocaleString('pt-BR')}. Máximo de {MAX_POR_HORA} por hora; pausa após 3 recusas.</div></div>
          <Interruptor ligado={auto} mudar={ligarAuto} />
        </div>
        {vigiando && <p className="pequeno suave" style={{ marginBottom: 0, marginTop: 10 }}>{voltas} consultas{Date.now() < esperarAte ? ' · Jupiter pediu uma pausa, retomando…' : ''}{executando ? ' · executando…' : ''}. A tela fica ligada e o app não tranca enquanto procura.</p>}
      </div>

      {melhor && (
        <div className={'cartao ' + (melhor.lucro >= lucroMin ? 'ok' : 'perigo')}>
          <div className="pequeno suave">Melhor agora</div>
          <div style={{ fontSize: 24, fontWeight: 800 }} className={melhor.lucro > 0 ? 'alta' : 'vermelho'}>{us(melhor.lucro)} <span style={{ fontSize: 15 }}>({pct(melhor.lucroPct)})</span></div>
          <div className="pequeno">{melhor.token.simbolo}: compra na {melhor.compraDex}, vende na {melhor.vendeDex} · ≈ {(melhor.lucro * dolar).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2, maximumFractionDigits: 2 })}</div>
          {melhor.lucro >= lucroMin && !auto && <button className="botao" style={{ marginTop: 10 }} disabled={executando || semSaldo} onClick={async () => { if (await confirmar(`Executar ${melhor.token.simbolo}: lucro mínimo garantido de US$ ${lucroMin}`)) tentar(melhor, false); }}>{executando ? <span className="carregando" /> : 'Executar com proteção'}</button>}
        </div>
      )}

      {lista.length > 0 && (
        <div className="cartao" style={{ padding: '4px 14px' }}>
          {TOKENS.map((t) => {
            const c = ultimas[t.simbolo];
            if (c === undefined) return null;
            return (
              <div key={t.simbolo} className="linha-info">
                <span><b>{t.simbolo}</b> <span className="suave pequeno">{c ? `${c.compraDex} → ${c.vendeDex}` : 'só 1 corretora, sem comparação'}</span></span>
                {c && <span className={c.lucro > 0 ? 'alta' : 'vermelho'}>{pct(c.lucroPct)}</span>}
              </div>
            );
          })}
        </div>
      )}

      <h2>Diário do robô</h2>
      <div className="cartao pequeno">
        <div className="linha-info"><span className="suave">Lucro realizado</span><b className={lucroTotal > 0 ? 'alta' : ''}>{us(lucroTotal)}</b></div>
        <div className="linha-info"><span className="suave">Recusas que cobraram taxa de rede</span><span>{taxasPagas} (≈ US$ {(taxasPagas * 0.002).toFixed(3)})</span></div>
        {registros.slice(0, 15).map((r) => (
          <div key={r.t} className="linha-info">
            <span>{new Date(r.t).toLocaleTimeString('pt-BR')} · {r.token} <span className="suave">{r.ok ? 'lucro' : r.motivo}</span></span>
            {r.assinatura ? <a href={`https://solscan.io/tx/${r.assinatura}`} target="_blank" rel="noreferrer" className={r.ok ? 'alta' : 'suave'}>{r.ok ? us(r.lucro) : 'ver'}</a> : <span className="suave">—</span>}
          </div>
        ))}
        {!registros.length && <p className="suave" style={{ margin: '8px 0 0' }}>Nenhuma operação ainda.</p>}
      </div>

      <div className="cartao pequeno suave">
        <b>A verdade:</b> robôs profissionais disputam essas diferenças em milissegundos, então elas aparecem raramente e duram pouco. Com a proteção você não perde o valor investido, só a taxa de rede quando a transação é enviada e recusada (cerca de US$ 0,002). Lucro com cripto é tributável: o diário fica salvo para a declaração.
      </div>
    </>
  );
}
