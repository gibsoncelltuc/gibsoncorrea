import { useEffect, useRef, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, Carregando, Interruptor, toast } from './comuns';
import { brl } from '../core/mercado';
import { RoboSolana } from './RoboSolana';
import {
  lerTudo, calcular, taxas, salvarTaxas, registrarMaximo, maximoHoje, NOMES, LINKS, TAXAS_PADRAO,
  type Leitura, type Oportunidade, type Fonte,
} from '../core/arbitragem';

const fmtPct = (v: number) => `${v >= 0 ? '+' : ''}${v.toFixed(2).replace('.', ',')}%`;

// Aviso sonoro curto (sem arquivo de áudio).
function bip() {
  try {
    const a = new AudioContext(); const o = a.createOscillator(); const g = a.createGain();
    o.frequency.value = 880; o.connect(g); g.connect(a.destination); g.gain.value = 0.15;
    o.start(); o.stop(a.currentTime + 0.35);
  } catch { /* sem som */ }
}

export function Arbitragem() {
  const { voltar } = useApp();
  const [valor, setValor] = useState(localStorage.getItem('arb_valor') || '1000');
  const [leitura, setLeitura] = useState<Leitura | null>(null);
  const [erro, setErro] = useState('');
  const [robo, setRobo] = useState(false);
  const [limiar, setLimiar] = useState(Number(localStorage.getItem('arb_limiar') || '0.3'));
  const [leituras, setLeituras] = useState(0);
  const [verTaxas, setVerTaxas] = useState(false);
  const [verGolpe, setVerGolpe] = useState(false);
  const [modo, setModo] = useState<'sol' | 'cex'>('sol');
  const [tx, setTx] = useState(taxas());
  const avisado = useRef(0);
  const trava = useRef<{ release: () => Promise<void> } | null>(null);

  const v = Number(valor.replace(/\./g, '').replace(',', '.')) || 0;
  const ops: Oportunidade[] = leitura && v > 0 ? calcular(leitura.ofertas, v, tx) : [];
  const melhor = ops[0];
  if (melhor) registrarMaximo(melhor);
  const max = maximoHoje();

  const ler = async () => {
    try { const l = await lerTudo(); setLeitura(l); setErro(l.ofertas.length ? '' : 'Nenhuma corretora respondeu agora.'); setLeituras((n) => n + 1); }
    catch { setErro('Sem conexão com as corretoras agora.'); }
  };
  useEffect(() => { ler(); }, []);
  useEffect(() => { localStorage.setItem('arb_valor', valor); }, [valor]);
  useEffect(() => { localStorage.setItem('arb_limiar', String(limiar)); }, [limiar]);

  // Robô vigia: lê tudo a cada 8 s enquanto ligado; mantém a tela acesa e não deixa o app trancar.
  useEffect(() => {
    if (!robo) return;
    (window as unknown as { __roboVigia?: boolean }).__roboVigia = true;
    const nav = navigator as unknown as { wakeLock?: { request: (t: string) => Promise<{ release: () => Promise<void> }> } };
    nav.wakeLock?.request('screen').then((w) => (trava.current = w)).catch(() => {});
    if ('Notification' in window && Notification.permission === 'default') Notification.requestPermission().catch(() => {});
    const t = setInterval(ler, 8000);
    return () => {
      clearInterval(t);
      (window as unknown as { __roboVigia?: boolean }).__roboVigia = false;
      trava.current?.release().catch(() => {}); trava.current = null;
    };
  }, [robo]);

  // Quando aparece oportunidade acima do limite: som, vibração e notificação.
  useEffect(() => {
    if (!melhor) return;
    if (!robo || melhor.lucroPct < limiar || Date.now() - avisado.current < 60_000) return;
    avisado.current = Date.now();
    const txt = `${melhor.par}: compre na ${NOMES[melhor.compraEm]} e venda na ${NOMES[melhor.vendeEm]} → ${fmtPct(melhor.lucroPct)} depois das taxas`;
    bip(); navigator.vibrate?.([200, 100, 200]); toast('Oportunidade! ' + txt);
    if ('Notification' in window && Notification.permission === 'granted') new Notification('Vortyx · arbitragem', { body: txt, icon: 'icone-192.png' });
  }, [leitura]);

  // Preço na moeda do par; resultado (lucro/custos) sempre em reais.
  const fmt = (o: Oportunidade, x: number) => (o.par.endsWith('/USD') ? 'US$ ' + x.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) : brl(x));
  const real = (o: Oportunidade, x: number) => (o.par.endsWith('/USD') ? x * o.dolar : x).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2, maximumFractionDigits: 2 });

  return (
    <div className="tela sem-menu">
      <Topo titulo="Radar de arbitragem" voltar={voltar} direita={<button className="voltar" onClick={() => setVerTaxas(true)} aria-label="Taxas"><Icone n="engrenagem" /></button>} />
      <div className="chips">
        <button className={'chip' + (modo === 'sol' ? ' ativo' : '')} onClick={() => setModo('sol')}><Icone n="robo" t={14} /> Robô na Solana (opera sozinho)</button>
        <button className={'chip' + (modo === 'cex' ? ' ativo' : '')} onClick={() => setModo('cex')}>Entre corretoras (radar)</button>
      </div>
      {modo === 'sol' && <RoboSolana />}
      {modo === 'cex' && (<>

      <div className="cartao destaque">
        <div className="pequeno suave">Quanto você colocaria em cada operação?</div>
        <input className="valor-grande" inputMode="decimal" value={valor} onChange={(e) => setValor(e.target.value)} placeholder="R$ 1.000" />
        <div className="chips" style={{ justifyContent: 'center', marginBottom: 0 }}>
          {['1000', '10000', '100000'].map((x) => <button key={x} className={'chip' + (valor === x ? ' ativo' : '')} onClick={() => setValor(x)}>{brl(+x).replace(',00', '')}</button>)}
        </div>
      </div>

      <div className="cartao">
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icone n="robo" cor={robo ? 'var(--acento-texto)' : 'var(--suave)'} />
          <div style={{ flex: 1 }}>
            <div style={{ fontWeight: 700 }}>Robô vigia {robo && <span className="alta pequeno">· ligado</span>}</div>
            <div className="pequeno suave">Lê 5 corretoras a cada 8 segundos e apita quando o lucro, já sem as taxas, passar de {fmtPct(limiar)}.</div>
          </div>
          <Interruptor ligado={robo} mudar={setRobo} />
        </div>
        {robo && (
          <>
            <div className="chips" style={{ marginTop: 10, marginBottom: 0 }}>
              {[0.1, 0.3, 0.5, 1].map((x) => <button key={x} className={'chip' + (limiar === x ? ' ativo' : '')} onClick={() => setLimiar(x)}>Avisar acima de {fmtPct(x)}</button>)}
            </div>
            <p className="pequeno suave" style={{ marginBottom: 0 }}>
              {leituras} leituras. Com o robô ligado a tela fica acesa e o app não tranca sozinho. Ele só vigia com o app aberto.
            </p>
          </>
        )}
      </div>

      {erro && <div className="cartao aviso">{erro} <button className="botao secundario" style={{ marginTop: 10 }} onClick={ler}>Tentar de novo</button></div>}
      {!leitura && !erro && <Carregando texto="Lendo o livro de ofertas das corretoras…" />}

      {leitura && melhor && (
        <div className={'cartao ' + (melhor.lucro > 0 ? 'ok' : 'perigo')}>
          <div className="pequeno suave">Melhor oportunidade agora</div>
          <div style={{ fontSize: 26, fontWeight: 800 }} className={melhor.lucro > 0 ? 'alta' : 'vermelho'}>
            {melhor.lucro > 0 ? '+' : '−'}{real(melhor, Math.abs(melhor.lucro))} <span style={{ fontSize: 16 }}>({fmtPct(melhor.lucroPct)})</span>
          </div>
          <div className="pequeno">{melhor.par}: compra na {NOMES[melhor.compraEm]}, vende na {NOMES[melhor.vendeEm]}</div>
          {melhor.lucro <= 0 && <div className="pequeno suave" style={{ marginTop: 6 }}>Hoje não compensa: a diferença de preço é menor que as taxas.</div>}
          {max && <div className="pequeno suave" style={{ marginTop: 6 }}>Melhor visto hoje: {fmtPct(max.lucroPct)} em {max.par} ({NOMES[max.compraEm]} → {NOMES[max.vendeEm]})</div>}
        </div>
      )}

      {leitura && (
        <>
          <h2>Todas as moedas, já com taxas</h2>
          {ops.map((o) => (
            <div key={o.par} className="cartao">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'baseline' }}>
                <b>{o.par.replace('/USD', '/dólar')}</b>
                <b className={o.lucro > 0 ? 'alta' : 'vermelho'}>{o.lucro > 0 ? '+' : '−'}{real(o, Math.abs(o.lucro))} · {fmtPct(o.lucroPct)}</b>
              </div>
              <div className="linha-info"><span className="suave">Compra na {NOMES[o.compraEm]}</span><span>{fmt(o, o.precoCompra)}</span></div>
              <div className="linha-info"><span className="suave">Vende na {NOMES[o.vendeEm]}</span><span>{fmt(o, o.precoVenda)}</span></div>
              <div className="linha-info"><span className="suave">Diferença de preço</span><span className={o.brutoPct > 0 ? 'alta' : 'vermelho'}>{fmtPct(o.brutoPct)}</span></div>
              <div className="linha-info"><span className="suave">Taxas + transferência</span><span className="vermelho">−{real(o, o.custos)}</span></div>
              {o.limitado != null && <div className="pequeno suave" style={{ marginTop: 6 }}>⚠️ No melhor preço só tem {o.limitado.toLocaleString('pt-BR', { maximumFractionDigits: 6 })} {o.par.split('/')[0]} (≈ {real(o, o.limitado * o.precoCompra)}). Acima disso o preço piora.</div>}
              {o.lucro > 0 && (
                <div style={{ display: 'flex', gap: 8, marginTop: 10 }}>
                  <a className="botao" style={{ textDecoration: 'none', minHeight: 44, fontSize: 15 }} href={LINKS[o.compraEm]} target="_blank" rel="noreferrer">Comprar na {NOMES[o.compraEm].split(' ')[0]}</a>
                  <a className="botao secundario" style={{ textDecoration: 'none', minHeight: 44, fontSize: 15 }} href={LINKS[o.vendeEm]} target="_blank" rel="noreferrer">Vender na {NOMES[o.vendeEm].split(' ')[0]}</a>
                </div>
              )}
            </div>
          ))}
          <p className="pequeno suave centro">
            Fontes: {(Object.keys(NOMES) as Fonte[]).map((f) => NOMES[f] + (leitura.falhas.includes(f) ? ' (fora do ar)' : '')).join(' · ')}<br />
            Atualizado às {new Date(leitura.t).toLocaleTimeString('pt-BR')} · <button onClick={ler} style={{ color: 'var(--acento-texto)', fontWeight: 700 }}>atualizar</button>
          </p>
        </>
      )}

      <div className="cartao aviso" onClick={() => setVerGolpe(true)} style={{ cursor: 'pointer' }}>
        <b>Viu "robô de arbitragem 100% automático" em live?</b>
        <div className="pequeno">Toque para ver os sinais de golpe antes de mandar dinheiro.</div>
      </div>

      <div className="cartao pequeno suave">
        <b>Como funciona de verdade:</b> você precisa de conta e saldo nas duas corretoras ao mesmo tempo (reais numa, cripto na outra), comprar e vender na mesma hora e depois rebalancear. A transferência entre elas demora (Bitcoin: 10 a 60 min) e o preço pode mudar no caminho. Quem lucra com isso são robôs profissionais com taxa quase zero e servidor ao lado da corretora. Lucro com cripto é tributável: guarde o extrato.
      </div>

      </>)}

      <Folha aberta={verTaxas} fechar={() => setVerTaxas(false)} titulo="Suas taxas por corretora (%)">
        <p className="pequeno suave">Use a taxa da SUA conta (quem paga taxa com BNB ou tem nível VIP paga menos). Padrão: tabela pública de quem executa na hora.</p>
        {(Object.keys(NOMES) as Fonte[]).map((f) => (
          <div key={f} className="campo">
            <label>{NOMES[f]}</label>
            <input className="entrada" inputMode="decimal" value={String(tx[f]).replace('.', ',')} onChange={(e) => setTx({ ...tx, [f]: Number(e.target.value.replace(',', '.')) || 0 })} />
          </div>
        ))}
        <button className="botao" onClick={() => { salvarTaxas(tx); setVerTaxas(false); toast('Taxas salvas'); }}>Salvar</button>
        <button className="botao secundario" style={{ marginTop: 8 }} onClick={() => { setTx({ ...TAXAS_PADRAO }); salvarTaxas({ ...TAXAS_PADRAO }); }}>Voltar ao padrão</button>
      </Folha>

      <Folha aberta={verGolpe} fechar={() => setVerGolpe(false)} titulo="Sinais de golpe">
        <ul className="pequeno" style={{ paddingLeft: 18, lineHeight: 1.6 }}>
          <li><b>Notificação na tela do vídeo</b> ("Pix recebido R$ 3.863,25") é imagem colada na edição. Não prova nada.</li>
          <li><b>"100% automático" e "sem risco"</b>: arbitragem real tem margem de 0,01% a 0,3% e quase sempre some com as taxas, como este radar mostra ao vivo.</li>
          <li><b>Pede para você depositar na plataforma ou no "robô" dele</b>, ou dar a chave de API com permissão de saque: é assim que o dinheiro some.</li>
          <li><b>Vende curso, grupo VIP ou licença do robô</b>: quem ganha é quem vende.</li>
          <li><b>Arbitragem P2P</b> (comprar USDT barato de desconhecidos e revender): risco de receber dinheiro de golpe, Pix devolvido pelo MED e conta bancária bloqueada.</li>
          <li><b>Ganho fixo por dia ou por indicação</b>: é pirâmide.</li>
        </ul>
        <p className="pequeno suave">Na dúvida, procure o CNPJ da empresa e veja se ela tem autorização do Banco Central ou da CVM.</p>
        <button className="botao" onClick={() => setVerGolpe(false)}>Entendi</button>
      </Folha>
    </div>
  );
}
