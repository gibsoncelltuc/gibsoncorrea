import { useEffect, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, Interruptor, Sparkline, toast } from './comuns';
import { contas, salvarContas, novaConta, ativosDe, resumo, iniciarRobo, ouvir, roboLigado, PRESETS, MERCADOS, type Conta } from '../core/bot';
import { nomeParams, NOME_EST, type Mercado } from '../core/estrategias';

const usd = (v: number) => 'US$ ' + v.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const pct = (v: number) => ((v >= 0 ? '+' : '') + (v * 100).toFixed(2) + '%').replace('.', ',');
const nomeM = (m: Mercado) => MERCADOS.find((x) => x.m === m)?.nome || m;

export function Bot() {
  const { voltar, confirmar } = useApp();
  const [lista, setLista] = useState<Conta[]>(contas());
  const [criar, setCriar] = useState(false);
  const [mercado, setMercado] = useState<Mercado>('memecoin');
  const [valor, setValor] = useState(1000);
  const [ocupado, setOcupado] = useState(false);
  const [ver, setVer] = useState<Conta | null>(null);
  const [verTeste, setVerTeste] = useState(false);
  useEffect(() => ouvir(() => setLista(contas())), []);
  useEffect(() => { if (contas().some((c) => c.ligado)) iniciarRobo(); }, []);

  const criarConta = async (m: Mercado, v: number) => {
    const ativos = await ativosDe(m);
    if (!ativos.length) throw new Error('não achei ativos de ' + nomeM(m));
    const c = novaConta(`${nomeM(m)} · ${usd(v).replace(',00', '')}`, m, v, ativos);
    salvarContas([...contas(), c]);
    return c;
  };
  const uma = async () => {
    setOcupado(true);
    try { await criarConta(mercado, valor); setLista(contas()); setCriar(false); iniciarRobo(); toast('Conta demo criada e robô ligado'); }
    catch (e) { toast((e as Error).message); }
    setOcupado(false);
  };
  const pacote = async () => {
    setOcupado(true);
    try {
      for (const [m, v] of [['memecoin', 1000], ['cripto', 5000], ['acoes', 10000], ['forex', 10000]] as [Mercado, number][]) await criarConta(m, v);
      setLista(contas()); iniciarRobo(); toast('4 contas demo criadas, robô ligado');
    } catch (e) { toast((e as Error).message); }
    setOcupado(false);
  };
  const alterar = (id: string, f: (c: Conta) => void) => { const l = contas(); const c = l.find((x) => x.id === id); if (c) { f(c); c.versao++; } salvarContas(l); setLista(l); if (l.some((x) => x.ligado)) iniciarRobo(); };
  const total = lista.reduce((s, c) => s + resumo(c).valor, 0), inicial = lista.reduce((s, c) => s + c.inicial, 0);

  return (
    <div className="tela sem-menu">
      <Topo titulo="Robô · contas demo" voltar={voltar} />
      <div className="cartao destaque">
        <div className="pequeno suave">Dinheiro de mentira, preços de verdade{roboLigado() ? ' · robô rodando a cada 30 s' : ''}</div>
        <div style={{ fontSize: 28, fontWeight: 800 }}>{usd(total)}</div>
        {inicial > 0 && <div className={total >= inicial ? 'verde' : 'vermelho'}>{pct(total / inicial - 1)} desde o início ({usd(total - inicial)})</div>}
        <div className="pequeno suave" style={{ marginTop: 6 }}>O robô roda enquanto o app estiver aberto. Se uma conta perder metade, ele troca sozinho para a próxima melhor configuração e recomeça.</div>
      </div>
      <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8, marginBottom: 12 }}>
        <button className="botao" style={{ margin: 0 }} onClick={() => setCriar(true)}><Icone n="robo" t={20} /> Nova conta</button>
        <button className="botao secundario" style={{ margin: 0 }} disabled={ocupado} onClick={pacote}>{ocupado ? <span className="carregando" /> : 'Pacote com 4'}</button>
      </div>
      <button className="cartao" style={{ width: '100%', textAlign: 'left', margin: '0 0 12px' }} onClick={() => setVerTeste(true)}>
        <b>Resultado dos testes (qual configuração venceu)</b>
        <div className="pequeno suave">Milhares de configurações testadas em meses de dados reais, validadas em período que o robô nunca viu.</div>
      </button>

      {!lista.length && <p className="pequeno suave centro">Crie uma conta demo para o robô começar a operar.</p>}
      {lista.map((c) => {
        const r = resumo(c);
        return (
          <button key={c.id} className="cartao" style={{ width: '100%', textAlign: 'left', margin: '0 0 10px' }} onClick={() => setVer(c)}>
            <div style={{ display: 'flex', alignItems: 'center', gap: 10 }}>
              <div style={{ flex: 1, minWidth: 0 }}>
                <b>{c.nome}</b>
                <div className="pequeno suave">{NOME_EST[c.params.est]} · {c.ativos.length} ativos{c.quebras ? ` · ${c.quebras} recomeço(s)` : ''}</div>
              </div>
              <span onClick={(e) => e.stopPropagation()}><Interruptor ligado={c.ligado} mudar={(x) => alterar(c.id, (k) => { k.ligado = x; })} /></span>
            </div>
            <div style={{ display: 'flex', alignItems: 'flex-end', gap: 10, marginTop: 8 }}>
              <div style={{ flex: 1 }}>
                <div style={{ fontSize: 20, fontWeight: 800 }}>{usd(r.valor)}</div>
                <div className="pequeno"><span className={r.retorno >= 0 ? 'verde' : 'vermelho'}>{pct(r.retorno)}</span> · {r.ops} operações · acerto {(r.acerto * 100).toFixed(0)}% · {r.abertas} abertas</div>
              </div>
              {c.curva.length > 2 && <div style={{ width: 90 }}><Sparkline dados={c.curva.map((x) => x[1])} cor={r.retorno >= 0 ? 'var(--verde)' : 'var(--vermelho)'} /></div>}
            </div>
            {c.erro && <div className="pequeno vermelho" style={{ marginTop: 4 }}>{c.erro}</div>}
          </button>
        );
      })}

      <Folha aberta={criar} fechar={() => setCriar(false)} titulo="Nova conta demo">
        <div className="campo"><label>Mercado</label>
          <div style={{ display: 'grid', gap: 8 }}>{MERCADOS.map((m) => (
            <button key={m.m} className="cartao" style={{ margin: 0, textAlign: 'left', border: mercado === m.m ? '1px solid var(--verde)' : undefined }} onClick={() => setMercado(m.m)}>
              <b>{m.nome}</b> <span className="pequeno suave">· {m.desc}</span>
              {PRESETS[m.m] && <div className="pequeno suave">Teste fora da amostra: <span className={PRESETS[m.m]!.fora >= 0 ? 'verde' : 'vermelho'}>{pct(PRESETS[m.m]!.fora)}</span> em {Math.round(PRESETS[m.m]!.dias * 0.3)} dias</div>}
            </button>))}</div>
        </div>
        <div className="campo"><label>Valor da conta</label>
          <div className="chips">{[1000, 5000, 10000].map((v) => <button key={v} className={'chip' + (valor === v ? ' ativo' : '')} onClick={() => setValor(v)}>{usd(v).replace(',00', '')}</button>)}</div>
        </div>
        <button className="botao" disabled={ocupado} onClick={uma}>{ocupado ? <span className="carregando" /> : 'Criar e ligar o robô'}</button>
      </Folha>

      <Folha aberta={!!ver} fechar={() => setVer(null)} titulo={ver?.nome}>
        {ver && (() => {
          const c = lista.find((x) => x.id === ver.id) || ver, r = resumo(c);
          return (
            <>
              <div className="pequeno suave">Configuração: {nomeParams(c.params)}</div>
              <div className="linha-info"><span className="suave">Valor</span><b>{usd(r.valor)} ({pct(r.retorno)})</b></div>
              <div className="linha-info"><span className="suave">Operações / acerto</span><b>{r.ops} / {(r.acerto * 100).toFixed(0)}%</b></div>
              {r.melhor && <div className="linha-info"><span className="suave">Melhor / pior</span><b><span className="verde">{usd(r.melhor.resultado)}</span> / <span className="vermelho">{usd(r.pior!.resultado)}</span></b></div>}
              <h3 style={{ margin: '12px 0 4px' }}>Posições abertas</h3>
              {!Object.keys(c.pos).length && <div className="pequeno suave">Nenhuma agora; esperando sinal.</div>}
              {Object.entries(c.pos).map(([k, p]) => {
                const atual = c.precos[k] ?? p.preco, res = p.lado * (atual - p.preco) * p.qtd;
                return <div key={k} className="linha-info"><span>{p.lado === 1 ? 'Compra' : 'Venda'} {k}</span><b className={res >= 0 ? 'verde' : 'vermelho'}>{usd(res)}</b></div>;
              })}
              <h3 style={{ margin: '12px 0 4px' }}>Últimas operações</h3>
              {!c.ops.length && <div className="pequeno suave">Ainda nenhuma.</div>}
              {c.ops.slice(0, 15).map((o, i) => (
                <div key={i} className="linha-info pequeno"><span>{new Date(o.tOut).toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' })} · {o.lado === 1 ? 'C' : 'V'} {o.ativo} · {o.motivo}</span><b className={o.resultado >= 0 ? 'verde' : 'vermelho'}>{usd(o.resultado)}</b></div>
              ))}
              {!!c.trocas.length && <><h3 style={{ margin: '12px 0 4px' }}>Ajustes automáticos</h3>{c.trocas.map((t) => <div key={t} className="pequeno suave">{t}</div>)}</>}
              <button className="botao secundario" style={{ marginTop: 12 }} onClick={async () => { if (await confirmar('Zerar esta conta demo')) { alterar(c.id, (k) => { k.saldo = k.inicial; k.pos = {}; k.ops = []; k.curva = [[Date.now(), k.inicial]]; k.visto = {}; }); toast('Conta zerada'); } }}>Zerar conta</button>
              <button className="botao perigo" onClick={async () => { if (await confirmar('Apagar esta conta demo')) { salvarContas(contas().filter((x) => x.id !== c.id)); setLista(contas()); setVer(null); } }}>Apagar conta</button>
            </>
          );
        })()}
      </Folha>

      <Folha aberta={verTeste} fechar={() => setVerTeste(false)} titulo="Resultado dos testes">
        <p className="pequeno suave">Cada configuração foi treinada em 70% do histórico e testada nos 30% finais, que ela nunca viu. Taxas e derrapagem incluídas.</p>
        {MERCADOS.map((m) => {
          const p = PRESETS[m.m];
          return (
            <div key={m.m} className="cartao" style={{ margin: '0 0 8px' }}>
              <b>{m.nome}</b>
              {!p ? <div className="pequeno suave">Nenhuma configuração passou nos filtros mínimos.</div> : (
                <div className="pequeno">
                  <div>Campeã: {p.nome}</div>
                  <div>Fora da amostra: <b className={p.fora >= 0 ? 'verde' : 'vermelho'}>{pct(p.fora)}</b> · pior queda {pct(-p.maxDD)} · acerto {(p.acerto * 100).toFixed(0)}% · {p.ops} operações</div>
                  <div className="suave">{p.testadas.toLocaleString('pt-BR')} configurações testadas; {p.quebraram.toLocaleString('pt-BR')} quebraram a conta no treino.</div>
                </div>
              )}
            </div>
          );
        })}
        <p className="pequeno suave">Resultado passado não garante futuro. Operar de verdade só depois de semanas de conta demo positiva.</p>
      </Folha>
    </div>
  );
}
