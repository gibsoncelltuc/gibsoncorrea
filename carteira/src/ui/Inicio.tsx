import { useMemo, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Logo, Topo, QR, copiar, toast, LeitorQR, Folha, Carregando } from './comuns';
import { brl, num, pct, usd } from '../core/mercado';
import { REDES, MOEDAS, enderecoDaRede, paraUnidades, textoUnidades, deUnidades, type Moeda } from '../core/redes';
import { type Posicao, registrar, atividades, contatos, salvarContatos } from '../core/carteira';
import { planejarBtc, taxasBtc, enviarBtc, enderecoBtcValido, type PlanoBtc } from '../core/btc';
import { taxaEvm, enviarEvm, enderecoEvmValido } from '../core/evm';
import { enviarSol, enviarToken, enderecoSolValido, TAXA_SOL, RESERVA_CONTA_TOKEN } from '../core/sol';

const oculto = '••••••';

export function Inicio() {
  const { posicoes, esconder, setEsconder, abrir, carregar, atualizando, falhas, sessao, irAba, dolar } = useApp();
  const [emUSD, setEmUSD] = useState(localStorage.getItem('ver_usd') === '1');
  const fmt = (v: number) => (emUSD ? usd(v / dolar) : brl(v));
  const total = posicoes?.reduce((s, p) => s + p.valorBRL, 0) ?? 0;
  const ontem = posicoes?.reduce((s, p) => s + (p.variacao != null ? p.valorBRL / (1 + p.variacao / 100) : p.valorBRL), 0) ?? 0;
  const varTotal = ontem ? ((total - ontem) / ontem) * 100 : 0;
  const comSaldo = (posicoes || []).filter((p) => p.quantidade > 0n).sort((a, b) => b.valorBRL - a.valorBRL);
  const principais = ['btc:BTC', 'eth:ETH', 'sol:SOL', 'sol:USDT'];
  const sugestoes = (posicoes || []).filter((p) => p.quantidade === 0n && principais.includes(p.moeda.chave));
  const semKit = !localStorage.getItem('kit_feito');
  const dolarizado = (posicoes || []).filter((p) => ['USDT', 'USDC'].includes(p.moeda.simbolo)).reduce((s, p) => s + p.valorBRL, 0);

  return (
    <div className="tela">
      <Topo
        titulo={sessao.dados.nome ? `Olá, ${sessao.dados.nome.split(' ')[0]}` : 'Vortyx'}
        direita={<button className="voltar" onClick={() => carregar()} aria-label="Atualizar">{atualizando ? <span className="carregando" /> : <Icone n="relogio" />}</button>}
      />
      <div className="saldo">
        <svg className="orbita" viewBox="0 0 400 200" aria-hidden>
          <g transform="rotate(-5 200 100)">
            <ellipse cx="200" cy="100" rx="186" ry="92" />
            <circle className="ponto" r="5" />
          </g>
        </svg>
        <button className="rotulo" onClick={() => setEsconder(!esconder)}>
          Saldo total <Icone n={esconder ? 'olhoFechado' : 'olho'} t={18} />
        </button>
        <button className="chip" style={{ marginLeft: 8, padding: '4px 10px' }} onClick={() => { setEmUSD(!emUSD); localStorage.setItem('ver_usd', emUSD ? '0' : '1'); }}>{emUSD ? 'US$' : 'R$'}</button>
        <div className="valor">{posicoes ? (esconder ? oculto : fmt(total)) : <span className="esqueleto" style={{ display: 'inline-block', width: 200, height: 44 }} />}</div>
        {posicoes && total > 0 && <div className={varTotal >= 0 ? 'alta' : 'vermelho'}>{pct(varTotal)} em 24h</div>}
        {posicoes && total > 0 && !esconder && <div className="pequeno suave" style={{ marginTop: 4 }}>{Math.round((dolarizado / total) * 100)}% dolarizado (USDT/USDC)</div>}
      </div>

      <div className="acoes">
        <button className="acao principal" onClick={() => irAba('pagar')}><span className="bola"><Icone n="qr" /></span>Pagar</button>
        <button className="acao" onClick={() => abrir('cobrar')}><span className="bola"><Icone n="receber" /></span>Receber</button>
        <button className="acao" onClick={() => abrir('enviar')}><span className="bola"><Icone n="enviar" /></span>Enviar</button>
        <button className="acao" onClick={() => abrir('trocar', { comprar: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v' })}><span className="bola"><Icone n="troca" /></span>Dolarizar</button>
      </div>

      <h2>Ganhar</h2>
      <div className="ferramentas">
        <button className="ferramenta" onClick={() => abrir('scalp')}><span className="ic"><Icone n="grafico" /></span><span><b>Vyx Scalp</b><span className="sub">Robô que compra e vende moedas novas</span></span></button>
        <button className="ferramenta tom-ouro" onClick={() => abrir('vyx')}><span className="ic"><Icone n="fogo" /></span><span><b>IA Vyx</b><span className="sub">Nota de risco de cada moeda</span></span></button>
        <button className="ferramenta tom-ouro" onClick={() => abrir('prontas')}><span className="ic"><Icone n="fogo" /></span><span><b>Moedas prontas</b><span className="sub">5 memecoins prontas para lançar</span></span></button>
        <button className="ferramenta" onClick={() => abrir('lancar')}><span className="ic"><Icone n="compartilhar" /></span><span><b>Lançar moeda</b><span className="sub">Simule e lance na pump.fun</span></span></button>
        <button className="ferramenta" onClick={() => abrir('meutoken')}><span className="ic"><Icone n="cartao" /></span><span><b>Meu token</b><span className="sub">Crie e administre a sua moeda</span></span></button>
        <button className="ferramenta tom-ciano" onClick={() => abrir('taxas')}><span className="ic"><Icone n="carteira" /></span><span><b>Taxas</b><span className="sub">Receba parte de cada troca</span></span></button>
      </div>
      <div className="atalhos">
        <button onClick={() => abrir('bot')}><Icone n="robo" t={18} />Robô de mercado</button>
        <button onClick={() => abrir('assistente')}><Icone n="mic" t={18} />Assistente</button>
        <button onClick={() => abrir('divulgar')}><Icone n="sino" t={18} />Divulgação</button>
        <button onClick={() => abrir('comunidade')}><Icone n="pessoas" t={18} />Comunidade</button>
        <button onClick={() => abrir('jogo')}><Icone n="robo" t={18} />Jogo</button>
      </div>

      {semKit && (
        <button className="cartao aviso" style={{ width: '100%', textAlign: 'left', display: 'flex', gap: 12, alignItems: 'center', marginTop: 12 }} onClick={() => abrir('kit')}>
          <Icone n="chave" cor="var(--ouro)" />
          <span style={{ flex: 1 }}><b>Crie seu plano B</b><br /><span className="pequeno suave">Recuperar a conta com uma frase que só você sabe.</span></span>
        </button>
      )}
      {falhas > 0 && posicoes && <p className="pequeno suave centro">Algumas redes não responderam agora. Toque no relógio para tentar de novo.</p>}

      <h2>Minhas moedas</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {!posicoes && [0, 1, 2].map((i) => <div key={i} className="esqueleto" style={{ height: 50, margin: '12px 0' }} />)}
        {posicoes && comSaldo.length === 0 && (
          <div className="centro" style={{ padding: '22px 6px' }}>
            <p style={{ margin: 0 }}><b>Sua carteira está vazia</b></p>
            <p className="suave pequeno">Toque em <b>Receber</b> para colocar dinheiro (Pix ou cripto). <button className="link" onClick={() => abrir('pix')}>Como colocar dinheiro</button></p>
          </div>
        )}
        {comSaldo.map((p) => <LinhaPosicao key={p.moeda.chave} p={p} esconder={esconder} fmt={fmt} onClick={() => abrir('ativo', p)} />)}
      </div>
      {posicoes && sugestoes.length > 0 && comSaldo.length < 3 && (
        <>
          <h2>Para começar</h2>
          <div className="cartao" style={{ padding: '4px 14px' }}>
            {sugestoes.map((p) => <LinhaPosicao key={p.moeda.chave} p={p} esconder={false} onClick={() => abrir('ativo', p)} />)}
          </div>
        </>
      )}
    </div>
  );
}

function LinhaPosicao({ p, esconder, onClick, fmt = brl }: { p: Posicao; esconder: boolean; onClick: () => void; fmt?: (v: number) => string }) {
  return (
    <button className="item" onClick={onClick}>
      <Logo simbolo={p.moeda.simbolo} img={p.moeda.icone} rede={p.moeda.rede} />
      <div className="meio">
        <div className="nome">{p.moeda.nome}</div>
        <div className="sub">{p.moeda.simbolo} · rede {REDES[p.moeda.rede].nome}</div>
      </div>
      <div className="dir">
        <div className="nome">{esconder ? oculto : fmt(p.valorBRL)}</div>
        <div className="sub">{esconder ? oculto : `${num(p.qtd)} ${p.moeda.simbolo}`}</div>
      </div>
    </button>
  );
}

export function Ativo({ p }: { p: Posicao }) {
  const { abrir, voltar, esconder } = useApp();
  return (
    <div className="tela sem-menu">
      <Topo titulo={p.moeda.nome} voltar={voltar} />
      <div className="centro">
        <div style={{ display: 'inline-block' }}><Logo simbolo={p.moeda.simbolo} img={p.moeda.icone} rede={p.moeda.rede} t={64} /></div>
        <div className="valor" style={{ fontSize: 34, fontWeight: 800, marginTop: 10 }}>{esconder ? oculto : brl(p.valorBRL)}</div>
        <div className="suave">{esconder ? oculto : `${num(p.qtd, 8)} ${p.moeda.simbolo}`}</div>
        {p.precoBRL > 0 && <div className="pequeno suave" style={{ marginTop: 6 }}>1 {p.moeda.simbolo} = {brl(p.precoBRL)} <span className={(p.variacao ?? 0) >= 0 ? 'alta' : 'vermelho'}>{pct(p.variacao)}</span></div>}
      </div>
      <div className="acoes" style={{ gridTemplateColumns: 'repeat(3,1fr)' }}>
        <button className="acao principal" onClick={() => abrir('receber', p.moeda)}><span className="bola"><Icone n="receber" /></span>Receber</button>
        <button className="acao" onClick={() => abrir('enviar', p.moeda)}><span className="bola"><Icone n="enviar" /></span>Enviar</button>
        {p.moeda.rede === 'sol' ? (
          <button className="acao" onClick={() => abrir('trocar', p.moeda)}><span className="bola"><Icone n="troca" /></span>Trocar</button>
        ) : p.moeda.gecko ? (
          <button className="acao" onClick={() => abrir('moeda', p.moeda.gecko)}><span className="bola"><Icone n="grafico" /></span>Gráfico</button>
        ) : <span />}
      </div>
      <div className="cartao pequeno suave">
        Rede: <b style={{ color: 'var(--texto)' }}>{REDES[p.moeda.rede].nome}</b>. Só receba {p.moeda.simbolo} por esta rede. Moeda mandada pela rede errada pode se perder.
      </div>
      <Historico rede={p.moeda.rede} />
    </div>
  );
}

function Historico({ rede }: { rede?: string }) {
  const { end } = useApp();
  const l = atividades().filter((a) => !rede || a.rede === rede).slice(0, 20);
  const explorer = rede ? `${REDES[rede as keyof typeof REDES].explorador}/address/${enderecoDaRede(rede as never, end)}` : '';
  return (
    <>
      <h2>Atividade</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {l.length === 0 && <p className="suave pequeno">Nada feito por aqui ainda.</p>}
        {l.map((a) => (
          <a key={a.t + a.hash} className="item" href={`${REDES[a.rede as keyof typeof REDES].explorador}/tx/${a.hash}`} target="_blank" rel="noreferrer" style={{ textDecoration: 'none', color: 'inherit' }}>
            <Icone n={a.tipo === 'enviou' ? 'enviar' : 'troca'} />
            <div className="meio"><div className="nome">{a.texto}</div><div className="sub">{new Date(a.t).toLocaleString('pt-BR')}</div></div>
            <Icone n="externo" t={18} />
          </a>
        ))}
        {explorer && <a className="item" href={explorer} target="_blank" rel="noreferrer" style={{ color: 'var(--acento-texto)', textDecoration: 'none' }}>Ver tudo (inclusive o que recebi) no explorador <Icone n="externo" t={16} /></a>}
      </div>
    </>
  );
}

// ---------- Escolher moeda ----------
function Escolher({ titulo, onEscolher, voltar, filtro }: { titulo: string; onEscolher: (m: Moeda) => void; voltar: () => void; filtro?: (p: Posicao) => boolean }) {
  const { posicoes } = useApp();
  const lista = posicoes
    ? posicoes.filter(filtro || (() => true)).sort((a, b) => b.valorBRL - a.valorBRL || (a.moeda.rede === 'sol' ? -1 : 1))
    : MOEDAS.map((m) => ({ moeda: m, qtd: 0, valorBRL: 0 }) as Posicao);
  return (
    <div className="tela sem-menu">
      <Topo titulo={titulo} voltar={voltar} />
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {lista.map((p) => (
          <button key={p.moeda.chave} className="item" onClick={() => onEscolher(p.moeda)}>
            <Logo simbolo={p.moeda.simbolo} img={p.moeda.icone} rede={p.moeda.rede} />
            <div className="meio"><div className="nome">{p.moeda.simbolo} <span className="suave" style={{ fontWeight: 500 }}>· {REDES[p.moeda.rede].nome}</span></div><div className="sub">{p.moeda.nome} · {REDES[p.moeda.rede].taxaAprox}</div></div>
            {p.qtd > 0 && <div className="dir sub">{num(p.qtd)}</div>}
          </button>
        ))}
      </div>
    </div>
  );
}

// ---------- Receber ----------
export function Receber({ moeda }: { moeda?: Moeda }) {
  const { end, voltar } = useApp();
  const [m, setM] = useState<Moeda | undefined>(moeda);
  if (!m) return <Escolher titulo="Receber qual moeda?" voltar={voltar} onEscolher={setM} />;
  const e = enderecoDaRede(m.rede, end);
  const compartilhar = () => navigator.share?.({ text: e }).catch(() => {});
  return (
    <div className="tela sem-menu">
      <Topo titulo={`Receber ${m.simbolo}`} voltar={moeda ? voltar : () => setM(undefined)} />
      <div className="centro"><span className="chip ativo" style={{ display: 'inline-block' }}>Rede {REDES[m.rede].nome}</span></div>
      <QR texto={m.rede === 'btc' ? `bitcoin:${e}` : e} />
      <div className="endereco">{e}</div>
      <button className="botao" style={{ marginTop: 14 }} onClick={() => copiar(e, 'Endereço copiado')}><Icone n="copiar" /> Copiar endereço</button>
      {'share' in navigator && <button className="botao secundario" onClick={compartilhar}><Icone n="compartilhar" /> Compartilhar</button>}
      <div className="cartao aviso pequeno" style={{ marginTop: 16 }}>
        Quem for te mandar tem que escolher a rede <b>{REDES[m.rede].nome}</b>.
        {m.rede !== 'btc' && m.rede !== 'sol' && <> O mesmo endereço serve para Ethereum, BNB Chain, Polygon e Base.</>}
      </div>
    </div>
  );
}

// ---------- Enviar ----------
function validar(rede: string, e: string) {
  return rede === 'btc' ? enderecoBtcValido(e) : rede === 'sol' ? enderecoSolValido(e) : enderecoEvmValido(e);
}

export function Enviar({ moeda, paraInicial = '' }: { moeda?: Moeda; paraInicial?: string }) {
  const app = useApp();
  const { posicoes, voltar, chaves, end, confirmar, carregar } = app;
  const [m, setM] = useState<Moeda | undefined>(moeda);
  const [para, setPara] = useState(paraInicial);
  const [valor, setValor] = useState('');
  const [emReais, setEmReais] = useState(false);
  const [lendo, setLendo] = useState(false);
  const [rev, setRev] = useState<null | { unidades: bigint; taxaTxt: string; planoBtc?: PlanoBtc; tudo: boolean }>(null);
  const [ocupado, setOcupado] = useState(false);
  const [feito, setFeito] = useState<string | null>(null);
  const [verContatos, setVerContatos] = useState(false);

  const pos = useMemo(() => posicoes?.find((p) => p.moeda.chave === m?.chave), [posicoes, m]);
  if (!m) return <Escolher titulo="Enviar qual moeda?" voltar={voltar} onEscolher={setM} filtro={(p) => p.quantidade > 0n} />;
  const saldo = pos?.quantidade ?? 0n;
  const preco = pos?.precoBRL ?? 0;
  const nativa = !m.contrato;

  const revisar = async (tudo = false) => {
    const dest = para.trim();
    if (!validar(m.rede, dest)) return toast(`Esse endereço não é da rede ${REDES[m.rede].nome}`);
    if (dest === enderecoDaRede(m.rede, end)) return toast('Esse é o seu próprio endereço');
    setOcupado(true);
    try {
      let unidades: bigint;
      if (tudo) unidades = saldo;
      else if (emReais) {
        if (!preco) throw new Error('Sem preço agora; digite em ' + m.simbolo);
        const r = Number(valor.replace(/\./g, '').replace(',', '.'));
        unidades = paraUnidades((r / preco).toFixed(Math.min(m.decimais, 12)), m.decimais);
      } else unidades = paraUnidades(valor, m.decimais);
      if (unidades <= 0n) throw new Error('Digite um valor');

      if (m.rede === 'btc') {
        const t = await taxasBtc();
        const plano = await planejarBtc(end.btc, tudo ? 'tudo' : unidades, t.normal);
        setRev({ unidades: plano.valor, planoBtc: plano, taxaTxt: `${textoUnidades(plano.taxa, 8)} BTC (${brl(deUnidades(plano.taxa, 8) * preco)})`, tudo });
      } else if (m.rede === 'sol') {
        const solPos = posicoes?.find((p) => p.moeda.chave === 'sol:SOL');
        const solPreco = solPos?.precoBRL ?? 0;
        if (nativa) {
          const taxa = TAXA_SOL * 3n;
          if (tudo) unidades = saldo - taxa;
          if (unidades + taxa > saldo) throw new Error('Saldo insuficiente (deixe um pouquinho de SOL para a taxa)');
          setRev({ unidades, taxaTxt: `~0,000005 SOL (${brl(0.000005 * solPreco)})`, tudo });
        } else {
          if (unidades > saldo) throw new Error('Saldo insuficiente');
          if ((solPos?.quantidade ?? 0n) < TAXA_SOL * 3n) throw new Error('Você precisa de um pouco de SOL (uns R$ 2) para pagar a taxa da rede Solana');
          setRev({ unidades, taxaTxt: `~0,000005 SOL (se o destino nunca teve ${m.simbolo}, até 0,002 SOL ≈ ${brl(deUnidades(RESERVA_CONTA_TOKEN, 9) * solPreco)})`, tudo });
        }
      } else {
        const taxa = await taxaEvm(m, end.evm, dest as `0x${string}`, unidades);
        const nat = posicoes?.find((p) => p.moeda.rede === m.rede && !p.moeda.contrato);
        const natPreco = nat?.precoBRL ?? 0;
        if (nativa) {
          if (tudo) unidades = saldo - taxa;
          if (unidades <= 0n || unidades + taxa > saldo) throw new Error('Saldo insuficiente para o valor + taxa');
        } else {
          if (unidades > saldo) throw new Error('Saldo insuficiente');
          if ((nat?.quantidade ?? 0n) < taxa) throw new Error(`Precisa de ${nat?.moeda.simbolo} na rede ${REDES[m.rede].nome} para pagar a taxa (~${brl(deUnidades(taxa, 18) * natPreco)})`);
        }
        setRev({ unidades, taxaTxt: `até ${num(deUnidades(taxa, 18), 8)} ${nat?.moeda.simbolo} (${brl(deUnidades(taxa, 18) * natPreco)})`, tudo });
      }
    } catch (e) {
      toast((e as Error).message);
    } finally {
      setOcupado(false);
    }
  };

  const enviar = async () => {
    if (!rev) return;
    if (!(await confirmar(`Confirmar envio de ${num(deUnidades(rev.unidades, m.decimais), 8)} ${m.simbolo}`))) return;
    setOcupado(true);
    try {
      const dest = para.trim();
      let hash: string;
      if (m.rede === 'btc') hash = await enviarBtc(chaves.btc.priv, chaves.btc.pub, end.btc, dest, rev.planoBtc!);
      else if (m.rede === 'sol') hash = nativa ? await enviarSol(chaves.sol.priv, dest, rev.unidades) : await enviarToken(chaves.sol.priv, m.contrato!, m.decimais, dest, rev.unidades);
      else hash = await enviarEvm(chaves.evm.priv, m, dest, rev.unidades);
      registrar({ tipo: 'enviou', texto: `Enviou ${num(deUnidades(rev.unidades, m.decimais), 8)} ${m.simbolo}`, rede: m.rede, hash });
      setFeito(hash);
      setTimeout(() => carregar(), 4000);
    } catch (e) {
      toast('Não enviado: ' + (e as Error).message.slice(0, 140));
    } finally {
      setOcupado(false);
    }
  };

  if (feito)
    return (
      <div className="tela sem-menu centro">
        <div style={{ margin: '60px auto 20px', width: 100, height: 100, borderRadius: 50, background: 'var(--alta-tinta)', display: 'grid', placeItems: 'center' }}><Icone n="check" t={56} cor="var(--alta)" g={3} /></div>
        <h1>Enviado!</h1>
        <p className="suave">{num(deUnidades(rev!.unidades, m.decimais), 8)} {m.simbolo} a caminho. {m.rede === 'btc' ? 'No Bitcoin a confirmação leva de 10 a 60 minutos.' : 'Em instantes chega lá.'}</p>
        <a className="botao secundario" href={`${REDES[m.rede].explorador}/tx/${feito}`} target="_blank" rel="noreferrer">Ver comprovante na blockchain <Icone n="externo" t={18} /></a>
        <button className="botao" onClick={voltar}>Pronto</button>
        {!contatos().some((c) => c.endereco === para.trim()) && (
          <button className="botao secundario" style={{ background: 'none', border: 0, color: 'var(--acento-texto)' }} onClick={() => {
            const nome = prompt('Nome para salvar este endereço:');
            if (nome) { salvarContatos([...contatos(), { nome, rede: m.rede, endereco: para.trim() }]); toast('Contato salvo'); }
          }}>Salvar endereço nos contatos</button>
        )}
      </div>
    );

  if (rev)
    return (
      <div className="tela sem-menu">
        <Topo titulo="Revise antes de enviar" voltar={() => setRev(null)} />
        <div className="centro" style={{ margin: '10px 0 20px' }}>
          <Logo simbolo={m.simbolo} img={m.icone} rede={m.rede} t={56} />
          <div style={{ fontSize: 32, fontWeight: 800, marginTop: 10 }}>{num(deUnidades(rev.unidades, m.decimais), 8)} {m.simbolo}</div>
          {preco > 0 && <div className="suave">≈ {brl(deUnidades(rev.unidades, m.decimais) * preco)}</div>}
        </div>
        <div className="cartao">
          <div className="linha-info"><span className="suave">Para</span><span style={{ fontFamily: 'monospace', fontSize: 13, maxWidth: '65%', wordBreak: 'break-all', textAlign: 'right' }}>{para.trim()}</span></div>
          <div className="linha-info"><span className="suave">Rede</span><b>{REDES[m.rede].nome}</b></div>
          <div className="linha-info"><span className="suave">Taxa da rede</span><span style={{ textAlign: 'right', maxWidth: '65%' }}>{rev.taxaTxt}</span></div>
        </div>
        <div className="cartao aviso pequeno">Envio em blockchain <b>não tem volta</b>. Confira as 4 primeiras e as 4 últimas letras do endereço com quem vai receber.</div>
        <button className="botao" disabled={ocupado} onClick={enviar}>{ocupado ? <><span className="carregando" /> Enviando…</> : 'Enviar agora'}</button>
      </div>
    );

  const lista = contatos().filter((c) => c.rede === m.rede || (m.rede !== 'btc' && m.rede !== 'sol' && c.endereco.startsWith('0x')));
  return (
    <div className="tela sem-menu">
      <Topo titulo={`Enviar ${m.simbolo}`} voltar={moeda ? voltar : () => setM(undefined)} />
      <div className="centro"><span className="chip ativo" style={{ display: 'inline-block' }}>Rede {REDES[m.rede].nome}</span></div>
      <div className="campo" style={{ marginTop: 14 }}>
        <label>Endereço de quem vai receber</label>
        <div className="com-botao">
          <input className="entrada" value={para} onChange={(e) => setPara(e.target.value)} placeholder="Cole ou leia o QR" autoCapitalize="none" autoCorrect="off" spellCheck={false} />
          <button className="mini" onClick={() => setLendo(true)} aria-label="Ler QR"><Icone n="camera" /></button>
        </div>
        <div style={{ display: 'flex', gap: 14, marginTop: 8 }}>
          <button className="pequeno link" onClick={async () => { try { setPara((await navigator.clipboard.readText()).trim()); } catch { toast('Cole segurando no campo'); } }}>Colar</button>
          {lista.length > 0 && <button className="pequeno link" onClick={() => setVerContatos(true)}>Meus contatos</button>}
        </div>
      </div>
      <div className="cartao">
        <input className="valor-grande" inputMode="decimal" value={valor} onChange={(e) => setValor(e.target.value)} placeholder="0" />
        <div className="centro suave">
          {emReais ? 'reais' : m.simbolo}
          {preco > 0 && valor && <> ≈ {emReais ? `${num(Number(valor.replace(',', '.')) / preco, 8)} ${m.simbolo}` : brl(Number(valor.replace(',', '.')) * preco)}</>}
        </div>
        <div style={{ display: 'flex', gap: 8, justifyContent: 'center', marginTop: 12 }}>
          {preco > 0 && <button className="chip" onClick={() => { setEmReais(!emReais); setValor(''); }}>Digitar em {emReais ? m.simbolo : 'R$'}</button>}
          <button className="chip" onClick={() => revisar(true)}>Enviar tudo</button>
        </div>
        <p className="centro pequeno suave">Disponível: {num(pos?.qtd ?? 0, 8)} {m.simbolo}</p>
      </div>
      <button className="botao" disabled={ocupado || !para || !valor} onClick={() => revisar(false)}>{ocupado ? <span className="carregando" /> : 'Continuar'}</button>
      <LeitorQR aberto={lendo} fechar={() => setLendo(false)} lido={(t) => setPara(t.replace(/^(bitcoin|ethereum|solana):/i, '').split(/[?@]/)[0])} />
      <Folha aberta={verContatos} fechar={() => setVerContatos(false)} titulo="Contatos">
        {lista.map((c) => (
          <button key={c.endereco} className="item" onClick={() => { setPara(c.endereco); setVerContatos(false); }}>
            <Icone n="pessoas" /><div className="meio"><div className="nome">{c.nome}</div><div className="sub">{c.endereco}</div></div>
          </button>
        ))}
      </Folha>
    </div>
  );
}

export function Carregar() {
  return <Carregando />;
}
