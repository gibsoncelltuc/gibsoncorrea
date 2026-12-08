import { useEffect, useRef, useState } from 'react';
import { createChart, type IChartApi } from 'lightweight-charts';
import { useApp } from './contexto';
import { Icone, Logo, Topo, Sparkline, Folha, Carregando, toast } from './comuns';
import {
  topMoedas, buscarMoeda, detalheMoeda, velas, termometro, brl, pct, compacto, usd, type MoedaMercado, type Termometro,
} from '../core/mercado';
import { emAlta, buscarTokens, type InfoToken } from '../core/sol';
import { alertas, salvarAlertas, type Alerta } from '../core/carteira';
import { SOL_MINT } from '../core/redes';

type Aba = 'top' | 'memes' | 'alta' | 'alertas';

export function Mercado() {
  const { abrir } = useApp();
  const [aba, setAba] = useState<Aba>('top');
  const [lista, setLista] = useState<MoedaMercado[] | null>(null);
  const [alta, setAlta] = useState<InfoToken[] | null>(null);
  const [busca, setBusca] = useState('');
  const [res, setRes] = useState<{ cg: { id: string; name: string; symbol: string; thumb: string; market_cap_rank: number }[]; sol: InfoToken[] } | null>(null);
  const [erro, setErro] = useState('');

  useEffect(() => {
    setErro('');
    if (aba === 'top' || aba === 'memes') {
      setLista(null);
      topMoedas(aba === 'memes' ? 'meme-token' : undefined).then(setLista).catch(() => setErro('Sem conexão com os preços agora. Tente em 1 minuto.'));
    }
    if (aba === 'alta') {
      setAlta(null);
      emAlta(40).then(setAlta).catch(() => setErro('Sem conexão agora.'));
    }
  }, [aba]);

  useEffect(() => {
    if (busca.trim().length < 2) return setRes(null);
    const t = setTimeout(async () => {
      const [cg, sol] = await Promise.all([buscarMoeda(busca).catch(() => []), buscarTokens(busca).catch(() => [])]);
      setRes({ cg, sol: sol.slice(0, 15) });
    }, 450);
    return () => clearTimeout(t);
  }, [busca]);

  return (
    <div className="tela">
      <Topo titulo="Mercado" direita={<button className="chip" onClick={() => abrir('noticias')}><Icone n="jornal" t={16} /> Notícias</button>} />
      <div className="com-botao campo">
        <input className="entrada" value={busca} onChange={(e) => setBusca(e.target.value)} placeholder="Buscar moeda ou memecoin…" />
      </div>
      {res ? (
        <div className="cartao" style={{ padding: '4px 14px' }}>
          {res.cg.length > 0 && <h2 style={{ margin: '10px 0 0' }}>Moedas</h2>}
          {res.cg.map((c) => (
            <button key={c.id} className="item" onClick={() => abrir('moeda', c.id)}>
              <Logo simbolo={c.symbol.toUpperCase()} img={c.thumb} />
              <div className="meio"><div className="nome">{c.name}</div><div className="sub">{c.symbol.toUpperCase()} {c.market_cap_rank ? `· nº ${c.market_cap_rank}` : ''}</div></div>
            </button>
          ))}
          {res.sol.length > 0 && <h2 style={{ margin: '10px 0 0' }}>Tokens da Solana (dá pra comprar aqui)</h2>}
          {res.sol.map((t) => <LinhaToken key={t.id} t={t} />)}
          {!res.cg.length && !res.sol.length && <p className="suave">Nada encontrado.</p>}
        </div>
      ) : (
        <>
          <div className="chips">
            <button className={'chip' + (aba === 'top' ? ' ativo' : '')} onClick={() => setAba('top')}>Principais</button>
            <button className={'chip' + (aba === 'memes' ? ' ativo' : '')} onClick={() => setAba('memes')}>Memecoins</button>
            <button className={'chip' + (aba === 'alta' ? ' ativo' : '')} onClick={() => setAba('alta')}><Icone n="fogo" t={14} /> Em alta agora</button>
            <button className={'chip' + (aba === 'alertas' ? ' ativo' : '')} onClick={() => setAba('alertas')}><Icone n="sino" t={14} /> Alertas</button>
            <button className="chip" onClick={() => abrir('vyx')}><Icone n="fogo" t={14} /> IA Vyx</button>
            <button className="chip" onClick={() => abrir('scalp')}><Icone n="grafico" t={14} /> Scalp</button>
            <button className="chip" onClick={() => abrir('bot')}><Icone n="grafico" t={14} /> Robô demo</button>
            <button className="chip" onClick={() => abrir('assistente')}><Icone n="mic" t={14} /> Assistente</button>
            <button className="chip" onClick={() => abrir('arbitragem')}><Icone n="robo" t={14} /> Arbitragem</button>
          </div>
          {erro && <div className="cartao aviso">{erro}</div>}
          {(aba === 'top' || aba === 'memes') && (
            <div className="cartao" style={{ padding: '4px 14px' }}>
              {!lista && !erro && <Carregando />}
              {lista?.map((c) => (
                <button key={c.id} className="item" onClick={() => abrir('moeda', c.id)}>
                  <Logo simbolo={c.symbol.toUpperCase()} img={c.image} />
                  <div className="meio"><div className="nome">{c.name}</div><div className="sub">{c.symbol.toUpperCase()} · {compacto(c.market_cap)}</div></div>
                  <Sparkline dados={c.sparkline_in_7d?.price || []} cor={c.price_change_percentage_24h >= 0 ? '#3ddc97' : '#ff6b6b'} />
                  <div className="dir" style={{ minWidth: 92 }}>
                    <div className="nome">{brl(c.current_price)}</div>
                    <div className={'sub ' + (c.price_change_percentage_24h >= 0 ? 'verde' : 'vermelho')}>{pct(c.price_change_percentage_24h)}</div>
                  </div>
                </button>
              ))}
            </div>
          )}
          {aba === 'alta' && (
            <>
              <p className="pequeno suave">Tokens da rede Solana mais negociados na última hora. Memecoin é aposta: só coloque o que aceita perder.</p>
              <div className="cartao" style={{ padding: '4px 14px' }}>
                {!alta && !erro && <Carregando />}
                {alta?.map((t) => <LinhaToken key={t.id} t={t} />)}
              </div>
            </>
          )}
          {aba === 'alertas' && <ListaAlertas />}
        </>
      )}
    </div>
  );
}

export function risco(t: InfoToken): { nivel: 'Baixo' | 'Médio' | 'Alto'; cor: string; motivos: string[] } {
  const m: string[] = [];
  let pontos = 0;
  if (t.audit?.mintAuthorityDisabled === false) { pontos += 3; m.push('O criador ainda pode fabricar mais moedas'); }
  if (t.audit?.freezeAuthorityDisabled === false) { pontos += 3; m.push('O criador pode congelar sua moeda'); }
  if ((t.audit?.topHoldersPercentage ?? 0) > 50) { pontos += 2; m.push(`Poucas carteiras têm ${Math.round(t.audit!.topHoldersPercentage!)}% de tudo`); }
  if ((t.liquidity ?? 0) < 50_000) { pontos += 2; m.push('Pouco dinheiro para vender (liquidez baixa)'); }
  if (!t.isVerified) { pontos += 1; m.push('Não verificado'); }
  if (t.organicScoreLabel === 'low') { pontos += 1; m.push('Movimento parece artificial'); }
  if (pontos >= 3) return { nivel: 'Alto', cor: '#ff6b6b', motivos: m };
  if (pontos >= 1) return { nivel: 'Médio', cor: '#f5c451', motivos: m };
  return { nivel: 'Baixo', cor: '#3ddc97', motivos: ['Verificado, liquidez boa, criador sem poderes especiais'] };
}

function LinhaToken({ t }: { t: InfoToken }) {
  const { abrir } = useApp();
  const r = risco(t);
  const v = t.stats24h?.priceChange;
  return (
    <button className="item" onClick={() => abrir('token', t)}>
      <Logo simbolo={t.symbol} img={t.icon} />
      <div className="meio">
        <div className="nome">{t.symbol} <span className="pequeno" style={{ color: r.cor }}>● risco {r.nivel.toLowerCase()}</span></div>
        <div className="sub">{t.name} · {t.mcap ? compacto(t.mcap) : '—'}</div>
      </div>
      <div className="dir">
        <div className="nome">{t.usdPrice ? usd(t.usdPrice) : '—'}</div>
        <div className={'sub ' + ((v ?? 0) >= 0 ? 'verde' : 'vermelho')}>{pct(v)}</div>
      </div>
    </button>
  );
}

function ListaAlertas() {
  const [l, setL] = useState<Alerta[]>(alertas());
  const perm = typeof Notification !== 'undefined' ? Notification.permission : 'denied';
  return (
    <>
      {perm === 'default' && (
        <button className="botao secundario" onClick={() => Notification.requestPermission().then(() => setL([...l]))}><Icone n="sino" /> Permitir notificações</button>
      )}
      <div className="cartao" style={{ padding: '4px 14px', marginTop: 10 }}>
        {l.length === 0 && <p className="suave">Abra uma moeda e toque em <b>Me avise</b> para criar um alerta.</p>}
        {l.map((a) => (
          <div key={a.id} className="item">
            <Icone n="sino" />
            <div className="meio"><div className="nome">{a.nome}</div><div className="sub">quando {a.acima ? 'subir para' : 'cair para'} {brl(a.preco)}</div></div>
            <button onClick={() => { const n = l.filter((x) => x.id !== a.id); salvarAlertas(n); setL(n); }}><Icone n="lixo" /></button>
          </div>
        ))}
      </div>
      <p className="pequeno suave">O aviso chega enquanto o Vortyx estiver aberto (ou em segundo plano no computador). Para ordem que executa sozinha mesmo com o app fechado, use <b>Ordem limite</b> em Trocar.</p>
    </>
  );
}

// Moedas do CoinGecko que dá para comprar aqui pela rede Solana
const NA_SOLANA: Record<string, { mint: string; nota?: string }> = {
  solana: { mint: SOL_MINT },
  bitcoin: { mint: 'cbbtcf3aa214zXHbiAZQwf4122FBYbraNdFqgw4iMij', nota: 'Você compra cbBTC: Bitcoin da Coinbase na rede Solana (1 cbBTC = 1 BTC).' },
  ethereum: { mint: '7vfCXTUXx5WJV5JADk17DUJ4ksgau7utNKj4b963voxs', nota: 'Você compra ETH na rede Solana (ponte Wormhole).' },
  tether: { mint: 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB' },
  'usd-coin': { mint: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v' },
  bonk: { mint: 'DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263' },
  dogwifcoin: { mint: 'EKpQGSJtjMFqKZ9KQanSqYXRcF8fBopzLHYxdM65zcjm' },
  jupiter: { mint: 'JUPyiwrYJFskUPiHa7hkeR8VUtAeFoSYbKedZNsDvCN' },
  'official-trump': { mint: '6p6xgHyF7AeE6TZkSmFsko444wqoP15icUSqi2jfGiPN' },
};

function Grafico({ dados }: { dados: Awaited<ReturnType<typeof velas>> }) {
  const el = useRef<HTMLDivElement>(null);
  useEffect(() => {
    if (!el.current || !dados.length) return;
    const c: IChartApi = createChart(el.current, {
      autoSize: true,
      layout: { background: { color: 'transparent' }, textColor: '#8f9bb3', fontSize: 11 },
      grid: { vertLines: { visible: false }, horzLines: { color: '#1c2433' } },
      rightPriceScale: { borderVisible: false },
      timeScale: { borderVisible: false, timeVisible: true },
      localization: { locale: 'pt-BR', priceFormatter: (p: number) => brl(p) },
      handleScroll: false,
      handleScale: false,
    });
    const s = c.addCandlestickSeries({ upColor: '#3ddc97', downColor: '#ff6b6b', borderVisible: false, wickUpColor: '#3ddc97', wickDownColor: '#ff6b6b' });
    s.setData(dados as never);
    c.timeScale().fitContent();
    return () => c.remove();
  }, [dados]);
  return <div className="grafico" ref={el} />;
}

export function DetalheMoeda({ id }: { id: string }) {
  const { voltar, abrir } = useApp();
  const [m, setM] = useState<MoedaMercado | null>(null);
  const [dias, setDias] = useState(1);
  const [v, setV] = useState<Awaited<ReturnType<typeof velas>>>([]);
  const [termo, setTermo] = useState<Termometro | null>(null);
  const [alerta, setAlerta] = useState(false);
  const [precoAlvo, setPrecoAlvo] = useState('');

  useEffect(() => {
    detalheMoeda(id).then((x) => setM(x || null)).catch(() => toast('Sem conexão'));
    const t = setInterval(() => detalheMoeda(id).then((x) => x && setM(x)).catch(() => {}), 30_000);
    return () => clearInterval(t);
  }, [id]);
  useEffect(() => {
    setV([]);
    velas(id, dias).then((d) => { setV(d); setTermo(termometro(d.map((x) => x.close))); }).catch(() => {});
  }, [id, dias]);

  if (!m) return <div className="tela sem-menu"><Topo titulo="" voltar={voltar} /><Carregando /></div>;
  const sol = NA_SOLANA[id];
  const criarAlerta = () => {
    const p = Number(precoAlvo.replace(/\./g, '').replace(',', '.'));
    if (!p) return toast('Digite um preço');
    salvarAlertas([...alertas(), { id: String(Date.now()), gecko: id, nome: m.name, acima: p > m.current_price, preco: p }]);
    if (typeof Notification !== 'undefined' && Notification.permission === 'default') Notification.requestPermission();
    setAlerta(false);
    toast('Alerta criado');
  };

  return (
    <div className="tela sem-menu">
      <Topo titulo={m.name} voltar={voltar} direita={<Logo simbolo={m.symbol.toUpperCase()} img={m.image} t={40} />} />
      <div style={{ fontSize: 34, fontWeight: 800 }}>{brl(m.current_price)}</div>
      <div className={m.price_change_percentage_24h >= 0 ? 'verde' : 'vermelho'}>{pct(m.price_change_percentage_24h)} hoje</div>
      <div className="chips" style={{ marginTop: 12 }}>
        {[[1, '24h'], [7, '7 dias'], [30, '30 dias'], [365, '1 ano']].map(([d, t]) => (
          <button key={d} className={'chip' + (dias === d ? ' ativo' : '')} onClick={() => setDias(d as number)}>{t}</button>
        ))}
      </div>
      {v.length ? <Grafico dados={v} /> : <div className="esqueleto" style={{ height: 260 }} />}

      {termo && (
        <div className="cartao" style={{ marginTop: 12 }}>
          <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
            <b>Termômetro</b>
            <span style={{ color: termo.cor, fontWeight: 700 }}>{termo.nota}</span>
          </div>
          {termo.rsi != null && (
            <div className="medidor" style={{ background: 'linear-gradient(90deg,#3ddc97,#f5c451,#ff6b6b)', position: 'relative', overflow: 'visible' }}>
              <div style={{ position: 'absolute', left: `calc(${termo.rsi}% - 6px)`, top: -4, width: 12, height: 16, borderRadius: 4, background: '#fff' }} />
            </div>
          )}
          <p className="pequeno suave" style={{ marginBottom: 0 }}>{termo.explica} Tendência no gráfico: <b>{termo.tendencia}</b>. Isso é uma ajuda, não uma previsão.</p>
        </div>
      )}

      <div className="cartao">
        <div className="linha-info"><span className="suave">Máxima 24h</span><span>{brl(m.high_24h)}</span></div>
        <div className="linha-info"><span className="suave">Mínima 24h</span><span>{brl(m.low_24h)}</span></div>
        <div className="linha-info"><span className="suave">Valor de mercado</span><span>R$ {compacto(m.market_cap)}</span></div>
        <div className="linha-info"><span className="suave">Volume 24h</span><span>R$ {compacto(m.total_volume)}</span></div>
      </div>

      {sol ? (
        <>
          <button className="botao" onClick={() => abrir('trocar', { comprar: sol.mint })}>Comprar {m.symbol.toUpperCase()}</button>
          {sol.nota && <p className="pequeno suave centro">{sol.nota}</p>}
        </>
      ) : (
        <p className="pequeno suave">Para comprar {m.name} de verdade, use uma corretora com Pix e mande para o seu endereço no Vortyx (veja a aba Pix).</p>
      )}
      <button className="botao secundario" onClick={() => setAlerta(true)}><Icone n="sino" /> Me avise no preço</button>

      <Folha aberta={alerta} fechar={() => setAlerta(false)} titulo={`Alerta de ${m.name}`}>
        <p className="suave">Hoje: {brl(m.current_price)}. Me avise quando chegar em:</p>
        <input className="valor-grande" inputMode="decimal" value={precoAlvo} onChange={(e) => setPrecoAlvo(e.target.value)} placeholder="R$ 0,00" autoFocus />
        <button className="botao" onClick={criarAlerta}>Criar alerta</button>
      </Folha>
    </div>
  );
}

export function DetalheToken({ t }: { t: InfoToken }) {
  const { voltar, abrir } = useApp();
  const r = risco(t);
  return (
    <div className="tela sem-menu">
      <Topo titulo={t.symbol} voltar={voltar} direita={<Logo simbolo={t.symbol} img={t.icon} t={40} />} />
      <div className="suave">{t.name}</div>
      <div style={{ fontSize: 32, fontWeight: 800 }}>{t.usdPrice ? usd(t.usdPrice) : '—'}</div>
      <div className={(t.stats24h?.priceChange ?? 0) >= 0 ? 'verde' : 'vermelho'}>{pct(t.stats24h?.priceChange)} em 24h</div>
      <div className="cartao" style={{ marginTop: 14, borderLeft: `4px solid ${r.cor}` }}>
        <b style={{ color: r.cor }}>Risco {r.nivel}</b>
        <ul style={{ margin: '8px 0 0', paddingLeft: 20, lineHeight: 1.6 }} className="pequeno">
          {r.motivos.map((x) => <li key={x}>{x}</li>)}
        </ul>
      </div>
      <div className="cartao">
        <div className="linha-info"><span className="suave">Valor de mercado</span><span>{t.mcap ? usd(t.mcap) : '—'}</span></div>
        <div className="linha-info"><span className="suave">Liquidez</span><span>{t.liquidity ? usd(t.liquidity) : '—'}</span></div>
        <div className="linha-info"><span className="suave">Endereço do token</span><span style={{ fontFamily: 'monospace', fontSize: 12 }}>{t.id.slice(0, 6)}…{t.id.slice(-6)}</span></div>
      </div>
      <a className="botao secundario" href={`https://dexscreener.com/solana/${t.id}`} target="_blank" rel="noreferrer">Ver gráfico completo <Icone n="externo" t={18} /></a>
      <button className="botao" onClick={() => abrir('trocar', { comprar: t.id })}>Comprar {t.symbol}</button>
      {r.nivel === 'Alto' && <p className="pequeno vermelho centro">Risco alto: muita gente perde tudo nesse tipo de moeda.</p>}
    </div>
  );
}
