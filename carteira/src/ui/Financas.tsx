import { useEffect, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, Carregando, toast } from './comuns';
import { gastos, resumo, dicas, orcamento, salvarOrcamento, apagarGasto, postosPerto, anotarPreco, type Posto } from '../core/financas';
import { atividades } from '../core/carteira';
import { brl, usd } from '../core/mercado';

const CORES: Record<string, string> = {
  Combustível: '#ffc34d', Mercado: '#8b6cff', Saúde: '#6ea8ff', 'Comida fora': '#ff9f6b', Transporte: '#b48cff',
  'Contas da casa': '#5ad1e6', Educação: '#e6d25a', Compras: '#ff6bb5', Outros: '#a29dc6',
};

export function Financas() {
  const { dolar } = useApp();
  const [aba, setAba] = useState<'resumo' | 'assistente' | 'extrato' | 'postos'>('resumo');
  const [verUSD, setVerUSD] = useState(localStorage.getItem('fin_usd') === '1');
  const [meta, setMeta] = useState(false);
  const [metaTxt, setMetaTxt] = useState(orcamento() ? String(orcamento()) : '');
  const [, recarregar] = useState(0);
  const r = resumo();
  const m = (v: number) => (verUSD ? usd(v / dolar) : brl(v));
  const meta$ = orcamento();
  const variacao = r.anterior ? ((r.total / Math.max(1, r.diasPassados)) * r.diasNoMes - r.anterior) / r.anterior * 100 : null;

  return (
    <div className="tela">
      <Topo titulo="Finanças" direita={<button className="chip ativo" onClick={() => { setVerUSD(!verUSD); localStorage.setItem('fin_usd', verUSD ? '0' : '1'); }}>{verUSD ? 'US$' : 'R$'}</button>} />
      <div className="chips">
        {([['resumo', 'Resumo'], ['assistente', 'Assistente'], ['extrato', 'Extrato'], ['postos', 'Postos']] as const).map(([a, t]) => (
          <button key={a} className={'chip' + (aba === a ? ' ativo' : '')} onClick={() => setAba(a)}>{t}</button>
        ))}
      </div>

      {aba === 'resumo' && (
        <>
          <div className="cartao destaque">
            <div className="suave pequeno">Gasto este mês</div>
            <div style={{ fontSize: 36, fontWeight: 800 }}>{m(r.total)}</div>
            <div className="pequeno suave">{r.qtd} {r.qtd === 1 ? 'pagamento' : 'pagamentos'}{variacao != null && <> · ritmo <b className={variacao > 0 ? 'vermelho' : 'alta'}>{variacao > 0 ? '+' : ''}{variacao.toFixed(0)}%</b> vs mês passado</>}</div>
            {meta$ > 0 && (
              <>
                <div className="medidor" style={{ marginTop: 12 }}><div style={{ width: `${Math.min(100, (r.total / meta$) * 100)}%`, background: r.total > meta$ ? 'var(--vermelho)' : 'var(--alta)' }} /></div>
                <div className="pequeno suave" style={{ marginTop: 6 }}>Meta: {m(meta$)} · falta {m(Math.max(0, meta$ - r.total))}</div>
              </>
            )}
            <button className="pequeno link" style={{ marginTop: 10 }} onClick={() => setMeta(true)}>{meta$ ? 'Mudar meta do mês' : 'Definir meta do mês'}</button>
          </div>
          <h2>Para onde foi</h2>
          <div className="cartao">
            {!r.porCat.length && <p className="suave" style={{ margin: 0 }}>Ainda sem gastos este mês. Pague pelo botão <b>Pagar</b> e eles aparecem aqui.</p>}
            {r.porCat.map(([c, v]) => (
              <div key={c} style={{ marginBottom: 12 }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: 15 }}><span>{c}</span><b>{m(v)}</b></div>
                <div className="medidor"><div style={{ width: `${(v / r.total) * 100}%`, background: CORES[c] || '#a29dc6' }} /></div>
              </div>
            ))}
          </div>
          <button className="cartao" style={{ width: '100%', textAlign: 'left', display: 'flex', gap: 12, alignItems: 'center' }} onClick={() => setAba('assistente')}>
            <Icone n="info" cor="var(--acento-texto)" />
            <span style={{ flex: 1 }}><b>{dicas()[0].titulo}</b><br /><span className="pequeno suave">{dicas()[0].texto}</span></span>
          </button>
        </>
      )}

      {aba === 'assistente' && (
        <>
          <p className="pequeno suave">Seu assistente olha os seus pagamentos aqui no aparelho (nada sai do celular) e mostra onde dá para economizar.</p>
          {dicas().map((d, i) => (
            <div key={i} className={'cartao ' + (d.tipo === 'alerta' ? 'aviso' : d.tipo === 'economia' ? 'ok' : '')}>
              <div style={{ display: 'flex', gap: 10, alignItems: 'center', marginBottom: 6 }}><Icone n={d.icone} t={20} /><b>{d.titulo}</b></div>
              <div className="pequeno">{d.texto}</div>
            </div>
          ))}
        </>
      )}

      {aba === 'extrato' && <Extrato m={m} recarregar={() => recarregar((x) => x + 1)} />}
      {aba === 'postos' && <Postos />}

      <Folha aberta={meta} fechar={() => setMeta(false)} titulo="Meta de gastos do mês (R$)">
        <input className="valor-grande" inputMode="decimal" value={metaTxt} onChange={(e) => setMetaTxt(e.target.value)} placeholder="R$ 0,00" autoFocus />
        <button className="botao" onClick={() => { salvarOrcamento(Number(metaTxt.replace(/\./g, '').replace(',', '.')) || 0); setMeta(false); toast('Meta salva'); }}>Salvar</button>
      </Folha>
    </div>
  );
}

function Extrato({ m, recarregar }: { m: (v: number) => string; recarregar: () => void }) {
  const l = gastos();
  const cripto = atividades();
  const itens = [
    ...l.map((g) => ({ t: g.t, k: 'g' + g.id, titulo: g.loja, sub: `${g.categoria} · ${g.via}${g.litros ? ` · ${g.litros} L` : ''}`, valor: '- ' + m(g.valorBRL), id: g.id })),
    ...cripto.map((a) => ({ t: a.t, k: 'c' + a.hash, titulo: a.texto, sub: 'Cripto', valor: '', id: '' })),
  ].sort((a, b) => b.t - a.t);
  const exportar = () => {
    const csv = ['data;loja;categoria;valor_brl;valor_usd;moeda;via;litros', ...l.map((g) => [new Date(g.t).toLocaleString('pt-BR'), g.loja, g.categoria, g.valorBRL.toFixed(2).replace('.', ','), g.valorUSD.toFixed(2).replace('.', ','), g.moeda, g.via, g.litros ?? ''].join(';'))].join('\n');
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['﻿' + csv], { type: 'text/csv' }));
    a.download = 'extrato-vortyx.csv';
    a.click();
  };
  let dia = '';
  return (
    <>
      {l.length > 0 && <button className="botao secundario" onClick={exportar}><Icone n="baixar" /> Baixar planilha (Excel)</button>}
      <div className="cartao" style={{ padding: '4px 14px', marginTop: 10 }}>
        {!itens.length && <p className="suave">Nada por aqui ainda.</p>}
        {itens.map((i) => {
          const d0 = new Date(i.t).toLocaleDateString('pt-BR', { weekday: 'long', day: '2-digit', month: 'long' });
          const d = d0.charAt(0).toUpperCase() + d0.slice(1);
          const cab = d !== dia ? ((dia = d), <div key={'d' + i.k} className="pequeno suave" style={{ padding: '12px 0 2px' }}>{d}</div>) : null;
          return (
            <div key={i.k}>
              {cab}
              <div className="item">
                <Icone n={i.id ? 'pix' : 'troca'} />
                <div className="meio"><div className="nome">{i.titulo}</div><div className="sub">{i.sub} · {new Date(i.t).toLocaleTimeString('pt-BR', { hour: '2-digit', minute: '2-digit' })}</div></div>
                {i.valor && <b>{i.valor}</b>}
                {i.id && <button onClick={() => { if (confirm('Apagar este gasto?')) { apagarGasto(i.id); recarregar(); } }}><Icone n="lixo" t={18} cor="var(--suave)" /></button>}
              </div>
            </div>
          );
        })}
      </div>
    </>
  );
}

function Postos() {
  const [l, setL] = useState<Posto[] | null>(null);
  const [erro, setErro] = useState('');
  const [preco, setPreco] = useState<Posto | null>(null);
  const [pTxt, setPTxt] = useState('');
  const buscar = () => {
    setErro('');
    setL(null);
    if (!navigator.geolocation) return setErro('Este aparelho não dá a localização.');
    navigator.geolocation.getCurrentPosition(
      (p) => postosPerto(p.coords.latitude, p.coords.longitude).then(setL).catch((e) => setErro(e.message)),
      () => setErro('Libere a localização para o Vortyx achar os postos perto de você.'),
      { enableHighAccuracy: true, timeout: 15000 },
    );
  };
  useEffect(buscar, []);
  return (
    <>
      <div className="cartao pequeno suave">
        Postos num raio de 5 km. O preço aparece quando você (ou o assistente, pelos seus pagamentos com litros) anota. Os postos com preço anotado vêm primeiro, do mais barato.
      </div>
      {erro && (
        <div className="cartao aviso">
          {erro}
          <button className="botao secundario" style={{ marginTop: 10 }} onClick={buscar}>Tentar de novo</button>
          <a className="botao secundario" style={{ marginTop: 8, textDecoration: 'none' }} href="https://www.google.com/maps/search/posto+de+gasolina/" target="_blank" rel="noreferrer">Ver postos no mapa</a>
        </div>
      )}
      {!l && !erro && <Carregando texto="Procurando postos perto de você…" />}
      {l && (
        <div className="cartao" style={{ padding: '4px 14px' }}>
          {!l.length && <p className="suave">Nenhum posto no mapa perto de você.</p>}
          {l.map((p) => (
            <div key={p.id} className="item">
              <Icone n="fogo" cor={p.precoVisto ? 'var(--ouro)' : 'var(--suave)'} />
              <div className="meio">
                <div className="nome">{p.nome}</div>
                <div className="sub">{p.dist.toFixed(1).replace('.', ',')} km{p.bandeira && p.bandeira !== p.nome ? ` · ${p.bandeira}` : ''}</div>
              </div>
              <button className="chip" style={p.precoVisto ? { color: 'var(--ouro)', fontWeight: 800 } : undefined} onClick={() => { setPreco(p); setPTxt(''); }}>{p.precoVisto ? `${brl(p.precoVisto)}/L` : 'Preço'}</button>
              <a className="chip ativo" href={`https://www.google.com/maps/dir/?api=1&destination=${p.lat},${p.lon}`} target="_blank" rel="noreferrer">Ir</a>
            </div>
          ))}
        </div>
      )}
      <Folha aberta={!!preco} fechar={() => setPreco(null)} titulo={`Preço da gasolina · ${preco?.nome}`}>
        <input className="valor-grande" inputMode="decimal" value={pTxt} onChange={(e) => setPTxt(e.target.value)} placeholder="R$ 0,00" autoFocus />
        <button className="botao" onClick={() => {
          const v = Number(pTxt.replace(',', '.'));
          if (!v) return toast('Digite o preço');
          anotarPreco(preco!.nome.toUpperCase(), v);
          setPreco(null);
          buscar();
        }}>Anotar</button>
      </Folha>
    </>
  );
}
