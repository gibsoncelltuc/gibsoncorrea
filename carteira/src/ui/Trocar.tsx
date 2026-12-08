// Trocar moedas na rede Solana (Jupiter) + ordem limite que roda com o app fechado
import { useEffect, useMemo, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Logo, Topo, Folha, toast, Carregando } from './comuns';
import { cotar, trocar, criarOrdem, minhasOrdens, cancelarOrdem, buscarTokens, infoMints, type Cotacao, type InfoToken, type Ordem } from '../core/sol';
import { SOL_MINT, USDC_SOL, paraUnidades, deUnidades, MOEDAS } from '../core/redes';
import { registrar } from '../core/carteira';
import { brl, num, usd } from '../core/mercado';
import { risco } from './Mercado';

interface Tok { mint: string; simbolo: string; nome: string; decimais: number; icone?: string; usd?: number }

const POPULARES = [
  SOL_MINT, USDC_SOL, 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB', 'cbbtcf3aa214zXHbiAZQwf4122FBYbraNdFqgw4iMij',
  '7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs', 'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN', 'DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263',
  'EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm',
];

const deInfo = (i: InfoToken): Tok => ({ mint: i.id, simbolo: i.symbol, nome: i.name, decimais: i.decimals, icone: i.icon, usd: i.usdPrice });

export function Trocar({ inicial }: { inicial?: { comprar?: string; vender?: string; limite?: number } }) {
  const app = useApp();
  const { posicoes, chaves, end, confirmar, carregar, dolar, voltar } = app;
  const [modo, setModo] = useState<'agora' | 'limite' | 'ordens'>(inicial?.limite ? 'limite' : 'agora');
  // 'comprar' = comprar o token de destino quando o preço DELE cair até o alvo (entrada no recuo)
  const [tipoLimite, setTipoLimite] = useState<'vender' | 'comprar'>(inicial?.limite ? 'comprar' : 'vender');
  const [de, setDe] = useState<Tok | null>(null);
  const [para, setPara] = useState<Tok | null>(null);
  const [qtd, setQtd] = useState('');
  const [cot, setCot] = useState<Cotacao | null>(null);
  const [cotando, setCotando] = useState(false);
  const [escolhendo, setEscolhendo] = useState<'de' | 'para' | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const [alvo, setAlvo] = useState(inicial?.limite ? String(+inicial.limite.toPrecision(6)) : '');
  const [erroCot, setErroCot] = useState('');

  const meusSol = useMemo(() => (posicoes || []).filter((p) => p.moeda.rede === 'sol' && p.quantidade > 0n), [posicoes]);
  const saldoDe = (posicoes || []).find((p) => p.moeda.rede === 'sol' && (p.moeda.contrato || SOL_MINT) === de?.mint)?.quantidade ?? 0n;

  // Começo: de = maior saldo em Solana (ou USDC), para = o que veio do Mercado
  useEffect(() => {
    (async () => {
      const mints = [inicial?.comprar, inicial?.vender, SOL_MINT, USDC_SOL, ...meusSol.map((p) => p.moeda.contrato || SOL_MINT)].filter(Boolean) as string[];
      const infos = await infoMints([...new Set(mints)]).catch(() => []);
      const mapa = new Map(infos.map((i) => [i.id, deInfo(i)]));
      const maior = [...meusSol].sort((a, b) => b.valorBRL - a.valorBRL)[0];
      const deMint = inicial?.vender || (maior && (maior.moeda.contrato || SOL_MINT) !== inicial?.comprar ? maior.moeda.contrato || SOL_MINT : inicial?.comprar === USDC_SOL ? SOL_MINT : USDC_SOL);
      const paraMint = inicial?.comprar || (deMint === SOL_MINT ? USDC_SOL : SOL_MINT);
      setDe(mapa.get(deMint) || null);
      setPara(mapa.get(paraMint) || null);
    })();
  }, []);

  // Cotação ao vivo
  useEffect(() => {
    setCot(null);
    setErroCot('');
    if (!de || !para || !qtd || modo !== 'agora') return;
    let u: bigint;
    try { u = paraUnidades(qtd, de.decimais); } catch { return; }
    if (u <= 0n) return;
    setCotando(true);
    const t = setTimeout(() => {
      cotar(de.mint, para.mint, u).then(setCot).catch((e) => setErroCot(e.message)).finally(() => setCotando(false));
    }, 500);
    const r = setInterval(() => cotar(de.mint, para.mint, u).then(setCot).catch(() => {}), 15000);
    return () => { clearTimeout(t); clearInterval(r); };
  }, [de, para, qtd, modo]);

  const porcentagem = (f: number) => {
    if (!de) return;
    let u = (saldoDe * BigInt(Math.round(f * 100))) / 100n;
    if (de.mint === SOL_MINT && f === 1) u -= 10_000_000n; // deixa 0,01 SOL para taxas
    if (u <= 0n) return toast('Saldo baixo');
    setQtd(String(deUnidades(u, de.decimais)));
  };

  const inverter = () => { setDe(para); setPara(de); setQtd(''); };

  const executar = async () => {
    if (!cot || !de || !para) return;
    const u = BigInt(cot.inAmount);
    if (u > saldoDe) return toast(`Saldo de ${de.simbolo} insuficiente`);
    const solSaldo = (posicoes || []).find((p) => p.moeda.chave === 'sol:SOL')?.quantidade ?? 0n;
    if (solSaldo < 3_000_000n) return toast('Você precisa de um pouco de SOL (uns R$ 2) para a taxa');
    if (!(await confirmar(`Trocar ${qtd} ${de.simbolo} por ${para.simbolo}`))) return;
    setOcupado(true);
    try {
      const sig = await trocar(chaves.sol.priv, cot);
      registrar({ tipo: 'trocou', texto: `Trocou ${qtd} ${de.simbolo} → ${num(deUnidades(BigInt(cot.outAmount), para.decimais))} ${para.simbolo}`, rede: 'sol', hash: sig });
      toast('Troca feita!');
      setQtd('');
      setTimeout(() => carregar(), 2500);
    } catch (e) {
      toast('Troca não feita: ' + (e as Error).message.slice(0, 120));
    } finally {
      setOcupado(false);
    }
  };

  const recebe = cot && para ? deUnidades(BigInt(cot.outAmount), para.decimais) : 0;
  const impacto = cot ? Number(cot.priceImpactPct) * 100 : 0;

  // Ordem limite
  const precoAtualDe = (tipoLimite === 'comprar' ? para?.usd : de?.usd) ?? 0;
  const alvoNum = Number(alvo.replace(',', '.'));
  const variacaoAlvo = precoAtualDe && alvoNum ? ((alvoNum - precoAtualDe) / precoAtualDe) * 100 : 0;
  const criarLimite = async () => {
    if (!de || !para || !para.usd) return toast('Sem preço agora');
    let u: bigint;
    try { u = paraUnidades(qtd, de.decimais); } catch { return toast('Valor inválido'); }
    if (u > saldoDe) return toast('Saldo insuficiente');
    if (!alvoNum) return toast('Digite o preço alvo');
    const comprar = tipoLimite === 'comprar';
    if (comprar && !de.usd) return toast('Sem preço agora');
    const valorUsd = Number(qtd.replace(',', '.')) * (comprar ? de.usd! : alvoNum);
    if (valorUsd < 5) return toast('Ordem mínima: US$ 5');
    const recebo = paraUnidades((valorUsd / (comprar ? alvoNum : para.usd)).toFixed(para.decimais), para.decimais);
    if (!(await confirmar(comprar ? `Ordem: comprar ${para.simbolo} a ${usd(alvoNum)} pagando ${qtd} ${de.simbolo}` : `Ordem: vender ${qtd} ${de.simbolo} a ${usd(alvoNum)}`))) return;
    setOcupado(true);
    try {
      const sig = await criarOrdem(chaves.sol.priv, de.mint, para.mint, u, recebo);
      registrar({ tipo: 'ordem', texto: `Ordem: ${qtd} ${de.simbolo} a ${usd(alvoNum)}`, rede: 'sol', hash: sig });
      toast('Ordem criada! Ela executa sozinha quando o preço chegar.');
      setQtd('');
      setModo('ordens');
    } catch (e) {
      toast('Ordem não criada: ' + (e as Error).message.slice(0, 120));
    } finally {
      setOcupado(false);
    }
  };

  const selDe = (t: Tok) => { if (t.mint === para?.mint) setPara(de); setDe(t); setQtd(''); };
  const selPara = (t: Tok) => { if (t.mint === de?.mint) setDe(para); setPara(t); };

  return (
    <div className="tela">
      <Topo titulo="Trocar" voltar={inicial ? voltar : undefined} />
      <div className="chips">
        <button className={'chip' + (modo === 'agora' ? ' ativo' : '')} onClick={() => setModo('agora')}>Trocar agora</button>
        <button className={'chip' + (modo === 'limite' ? ' ativo' : '')} onClick={() => setModo('limite')}>Ordem limite</button>
        <button className={'chip' + (modo === 'ordens' ? ' ativo' : '')} onClick={() => setModo('ordens')}>Minhas ordens</button>
      </div>

      {modo === 'ordens' ? <Ordens endereco={end.sol} priv={chaves.sol.priv} confirmar={confirmar} /> : (
        <>
          <div className="cartao">
            <div className="pequeno suave">Você paga</div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginTop: 6 }}>
              <BotaoToken t={de} onClick={() => setEscolhendo('de')} />
              <input className="valor-grande" style={{ textAlign: 'right', fontSize: 28 }} inputMode="decimal" value={qtd} onChange={(e) => setQtd(e.target.value)} placeholder="0" />
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: 6 }}>
              <span className="pequeno suave">Saldo: {de ? num(deUnidades(saldoDe, de.decimais)) : 0}</span>
              <span style={{ display: 'flex', gap: 6 }}>
                <button className="chip" style={{ padding: '5px 10px' }} onClick={() => porcentagem(0.5)}>50%</button>
                <button className="chip" style={{ padding: '5px 10px' }} onClick={() => porcentagem(1)}>Máx</button>
              </span>
            </div>
          </div>
          <div className="centro" style={{ margin: '-6px 0' }}>
            <button className="voltar" style={{ display: 'inline-grid', border: '4px solid var(--fundo)', background: 'var(--cartao2)' }} onClick={inverter} aria-label="Inverter"><Icone n="troca" /></button>
          </div>
          <div className="cartao">
            <div className="pequeno suave">Você recebe {modo === 'agora' ? '(aproximado)' : ''}</div>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10, marginTop: 6 }}>
              <BotaoToken t={para} onClick={() => setEscolhendo('para')} />
              <div className="valor-grande" style={{ textAlign: 'right', fontSize: 28, color: cot ? 'var(--texto)' : 'var(--suave)' }}>
                {modo === 'agora' ? (cotando ? <span className="carregando" /> : cot ? num(recebe) : '0') : (para?.usd && alvoNum && qtd ? num((Number(qtd.replace(',', '.')) * alvoNum) / para.usd) : '0')}
              </div>
            </div>
            {modo === 'agora' && cot && para?.usd != null && <div className="pequeno suave" style={{ textAlign: 'right' }}>≈ {brl(recebe * para.usd * dolar)}</div>}
          </div>

          {modo === 'agora' && (
            <>
              {erroCot && <div className="cartao aviso pequeno">{erroCot.includes('No routes') || erroCot.includes('rota') ? 'Não tem como trocar esse par agora (pouca liquidez).' : erroCot}</div>}
              {cot && (
                <div className="cartao pequeno">
                  <div className="linha-info"><span className="suave">Preço</span><span>1 {de?.simbolo} ≈ {num(recebe / Number(qtd.replace(',', '.')))} {para?.simbolo}</span></div>
                  <div className="linha-info"><span className="suave">Impacto no preço</span><span className={impacto > 3 ? 'vermelho' : ''}>{impacto < 0.01 ? '< 0,01%' : impacto.toFixed(2).replace('.', ',') + '%'}</span></div>
                  <div className="linha-info"><span className="suave">Por onde passa</span><span>{cot.routePlan.map((r) => r.swapInfo.label).filter(Boolean).slice(0, 2).join(' + ') || 'Jupiter'}</span></div>
                  {cot.platformFee ? <div className="linha-info"><span className="suave">Taxa do app</span><span>{(Number((cot.platformFee as { feeBps: number }).feeBps) / 100).toLocaleString('pt-BR')}% (já descontada)</span></div> : null}
                  <div className="linha-info"><span className="suave">Proteção</span><span>preço protegido até 1% de variação</span></div>
                </div>
              )}
              {impacto > 5 && <div className="cartao perigo pequeno">Impacto alto: você vai perder {impacto.toFixed(1)}% só na troca. Tente um valor menor.</div>}
              <button className="botao" disabled={!cot || ocupado} onClick={executar}>{ocupado ? <><span className="carregando" /> Trocando…</> : 'Trocar'}</button>
            </>
          )}

          {modo === 'limite' && (
            <>
              <div className="cartao">
                <div className="chips" style={{ justifyContent: 'center' }}>
                  <button className={'chip' + (tipoLimite === 'comprar' ? ' ativo' : '')} onClick={() => setTipoLimite('comprar')}>Comprar {para?.simbolo} mais barato</button>
                  <button className={'chip' + (tipoLimite === 'vender' ? ' ativo' : '')} onClick={() => setTipoLimite('vender')}>Vender {de?.simbolo} mais caro</button>
                </div>
                <div className="pequeno suave">{tipoLimite === 'comprar' ? `Comprar ${para?.simbolo ?? ''} quando o preço cair para (dólar)` : `Vender ${de?.simbolo ?? ''} quando o preço chegar em (dólar)`}</div>
                <input className="valor-grande" inputMode="decimal" value={alvo} onChange={(e) => setAlvo(e.target.value)} placeholder={precoAtualDe ? String(+precoAtualDe.toPrecision(6)) : '0'} />
                <div className="centro pequeno suave">Agora: {precoAtualDe ? usd(precoAtualDe) : '—'} {alvoNum > 0 && precoAtualDe > 0 && <b className={variacaoAlvo >= 0 ? 'verde' : 'vermelho'}>({variacaoAlvo >= 0 ? '+' : ''}{variacaoAlvo.toFixed(1)}%)</b>}</div>
                <div className="chips" style={{ justifyContent: 'center', marginTop: 10 }}>
                  {(tipoLimite === 'comprar' ? [-5, -10, -15, -20, -30] : [5, 10, 25, 50, 100]).map((p) => <button key={p} className="chip" onClick={() => setAlvo(String(+(precoAtualDe * (1 + p / 100)).toPrecision(6)))}>{p > 0 ? '+' : ''}{p}%</button>)}
                </div>
              </div>
              <div className="cartao ok pequeno">A ordem fica gravada na blockchain e <b>executa sozinha</b>, mesmo com o celular desligado. Você pode cancelar quando quiser e o dinheiro volta. Mínimo US$ 5.</div>
              <button className="botao" disabled={ocupado || !qtd || !alvo} onClick={criarLimite}>{ocupado ? <span className="carregando" /> : 'Criar ordem'}</button>
            </>
          )}
        </>
      )}
      <EscolherToken aberto={escolhendo !== null} fechar={() => setEscolhendo(null)} meus={escolhendo === 'de'} escolher={(t) => (escolhendo === 'de' ? selDe(t) : selPara(t))} />
    </div>
  );
}

function BotaoToken({ t, onClick }: { t: Tok | null; onClick: () => void }) {
  return (
    <button onClick={onClick} style={{ display: 'flex', alignItems: 'center', gap: 8, background: 'var(--cartao2)', borderRadius: 999, padding: '6px 12px 6px 6px', flexShrink: 0 }}>
      {t ? <Logo simbolo={t.simbolo} img={t.icone} t={30} /> : <span className="carregando" />}
      <b>{t?.simbolo || '…'}</b>
      <span className="suave">▾</span>
    </button>
  );
}

function EscolherToken({ aberto, fechar, escolher, meus }: { aberto: boolean; fechar: () => void; escolher: (t: Tok) => void; meus: boolean }) {
  const { posicoes } = useApp();
  const [q, setQ] = useState('');
  const [lista, setLista] = useState<InfoToken[] | null>(null);
  useEffect(() => {
    if (!aberto) return;
    const t = setTimeout(async () => {
      if (q.trim().length >= 2) setLista(await buscarTokens(q.trim()).catch(() => []));
      else {
        const mints = meus
          ? (posicoes || []).filter((p) => p.moeda.rede === 'sol' && p.quantidade > 0n).map((p) => p.moeda.contrato || SOL_MINT)
          : POPULARES;
        const infos = await infoMints(mints.length ? mints : POPULARES).catch(() => []);
        setLista(infos.sort((a, b) => mints.indexOf(a.id) - mints.indexOf(b.id)));
      }
    }, 350);
    return () => clearTimeout(t);
  }, [q, aberto, meus]);
  return (
    <Folha aberta={aberto} fechar={fechar} titulo={meus ? 'Pagar com' : 'Receber qual moeda?'}>
      <input className="entrada" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Nome, símbolo ou endereço do token" style={{ marginBottom: 8 }} />
      {meus && !q && <p className="pequeno suave">Suas moedas na rede Solana:</p>}
      {!lista ? <Carregando /> : lista.map((i) => {
        const r = risco(i);
        return (
          <button key={i.id} className="item" onClick={() => { escolher(deInfo(i)); fechar(); setQ(''); }}>
            <Logo simbolo={i.symbol} img={i.icon} />
            <div className="meio"><div className="nome">{i.symbol} {i.isVerified && <Icone n="check" t={14} cor="var(--verde)" />}</div><div className="sub">{i.name}</div></div>
            <span className="pequeno" style={{ color: r.cor }}>risco {r.nivel.toLowerCase()}</span>
          </button>
        );
      })}
      {lista && !lista.length && <p className="suave">Nada encontrado.{meus && ' Você ainda não tem moedas na rede Solana. Veja a aba Pix para colocar USDT.'}</p>}
    </Folha>
  );
}

function Ordens({ endereco, priv, confirmar }: { endereco: string; priv: Uint8Array; confirmar: (t: string) => Promise<boolean> }) {
  const [l, setL] = useState<Ordem[] | null>(null);
  const [infos, setInfos] = useState<Map<string, InfoToken>>(new Map());
  const carregar = () => minhasOrdens(endereco).then(async (o) => {
    setL(o);
    const i = await infoMints([...new Set(o.flatMap((x) => [x.inputMint, x.outputMint]))]).catch(() => []);
    setInfos(new Map(i.map((x) => [x.id, x])));
  }).catch(() => setL([]));
  useEffect(() => { carregar(); }, []);
  const cancelar = async (o: Ordem) => {
    if (!(await confirmar('Cancelar ordem'))) return;
    try {
      const sig = await cancelarOrdem(priv, o.orderKey);
      registrar({ tipo: 'cancelou', texto: 'Cancelou uma ordem limite', rede: 'sol', hash: sig });
      toast('Ordem cancelada, o dinheiro voltou');
      carregar();
    } catch (e) {
      toast((e as Error).message);
    }
  };
  if (!l) return <Carregando />;
  if (!l.length) return <div className="cartao suave">Nenhuma ordem aberta.</div>;
  return (
    <div className="cartao" style={{ padding: '4px 14px' }}>
      {l.map((o) => {
        const a = infos.get(o.inputMint), b = infos.get(o.outputMint);
        return (
          <div key={o.orderKey} className="item">
            <Logo simbolo={a?.symbol || '?'} img={a?.icon} />
            <div className="meio">
              <div className="nome">{num(Number(o.makingAmount))} {a?.symbol} → {num(Number(o.takingAmount))} {b?.symbol}</div>
              <div className="sub">criada em {new Date(o.createdAt).toLocaleDateString('pt-BR')}</div>
            </div>
            <button className="chip" onClick={() => cancelar(o)}>Cancelar</button>
          </div>
        );
      })}
    </div>
  );
}

export const _moedasSol = MOEDAS.filter((m) => m.rede === 'sol');
