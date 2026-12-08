import { useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, copiar } from './comuns';
import { KITS, AVISO, apresentacao, perfisKit, postsKit, type Kit } from '../core/kits';

const quando = (d: number) => (d === 0 ? 'Dia do lançamento' : d < 0 ? `${-d} ${d === -1 ? 'dia' : 'dias'} antes` : `${d} ${d === 1 ? 'dia' : 'dias'} depois`);

// Cinco memecoins prontas: logo, ficha, apresentação, perfis das redes, posts e botão de lançar.
export function MoedasProntas() {
  const { voltar, abrir } = useApp();
  const [sel, setSel] = useState<Kit | null>(null);
  const [aba, setAba] = useState<'projeto' | 'redes' | 'posts'>('projeto');

  if (sel) {
    const ps = perfisKit(sel), posts = postsKit(sel);
    return (
      <div className="tela sem-menu">
        <Topo titulo={sel.nome} voltar={() => setSel(null)} />
        <div style={{ display: 'flex', gap: 14, alignItems: 'center', marginBottom: 14 }}>
          <img src={`./kits/${sel.id}.png`} alt="" style={{ width: 84, height: 84, borderRadius: 24 }} />
          <div><b style={{ fontSize: 18 }}>${sel.simbolo}</b><div className="suave">{sel.lema}</div></div>
        </div>
        <button className="botao" onClick={() => abrir('lancar', sel)}><Icone n="fogo" t={20} /> Lançar {sel.simbolo} na pump.fun</button>
        <a className="botao secundario" style={{ textDecoration: 'none' }} href={`./kits/${sel.id}.png`} download={`${sel.simbolo}.png`}><Icone n="baixar" t={20} /> Baixar a logo</a>
        <div className="chips" style={{ marginTop: 16 }}>
          {(['projeto', 'redes', 'posts'] as const).map((a) => <button key={a} className={'chip' + (aba === a ? ' ativo' : '')} onClick={() => setAba(a)}>{a === 'projeto' ? 'Apresentação' : a === 'redes' ? 'Perfis das redes' : 'Posts prontos'}</button>)}
        </div>

        {aba === 'projeto' && (
          <>
            <div className="cartao"><b>A história</b><p className="suave" style={{ marginBottom: 0 }}>{sel.historia}</p></div>
            <div className="cartao"><b>O objetivo</b><p className="suave" style={{ marginBottom: 0 }}>{sel.objetivo}</p></div>
            <div className="cartao"><b>O que vamos fazer</b><ul className="suave" style={{ paddingLeft: 18, marginBottom: 0, lineHeight: 1.6 }}>{sel.planos.map((p) => <li key={p}>{p}</li>)}</ul></div>
            <div className="cartao"><b>Ficha da moeda (vai na pump.fun)</b><p className="suave pequeno" style={{ marginBottom: 0 }}>{sel.descricao}</p></div>
            <div className="cartao aviso pequeno">{AVISO}</div>
            <button className="botao secundario" onClick={() => copiar(apresentacao(sel), 'Apresentação copiada')}><Icone n="copiar" t={20} /> Copiar a apresentação inteira</button>
          </>
        )}

        {aba === 'redes' && (
          <>
            <p className="pequeno suave">Crie cada perfil com estes dados. Depois cole os links do X e do Telegram na tela de lançar: eles vão gravados na ficha da moeda.</p>
            {ps.map((p) => (
              <div key={p.rede} className="cartao">
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}><b>{p.rede}</b><a className="link pequeno" href={p.criar} target="_blank" rel="noreferrer">Criar perfil</a></div>
                <div className="linha-info"><span className="suave">Nome</span><button className="link" onClick={() => copiar(p.nome)}>{p.nome}</button></div>
                <div className="linha-info"><span className="suave">Usuário</span><button className="link" onClick={() => copiar(p.usuario)}>@{p.usuario}</button></div>
                <p className="pequeno" style={{ margin: '10px 0 8px', whiteSpace: 'pre-line' }}>{p.bio}</p>
                <button className="pequeno link" onClick={() => copiar(p.bio, 'Bio copiada')}>Copiar bio</button>
              </div>
            ))}
          </>
        )}

        {aba === 'posts' && (
          <>
            <p className="pequeno suave">Calendário de 10 dias. Troque {'{CA}'} pelo endereço da moeda depois de lançar. Para postar sozinho no Telegram e no Discord, use a tela Divulgação.</p>
            {posts.map((p, i) => (
              <div key={i} className="cartao">
                <div className="pequeno suave">{quando(p.dia)}</div>
                <b>{p.titulo}</b>
                <p style={{ whiteSpace: 'pre-line', margin: '8px 0' }}>{p.texto}</p>
                {p.video && <p className="pequeno suave" style={{ marginTop: 0 }}>Vídeo: {p.video}</p>}
                <button className="pequeno link" onClick={() => copiar(p.texto, 'Post copiado')}>Copiar post</button>
              </div>
            ))}
          </>
        )}
      </div>
    );
  }

  return (
    <div className="tela sem-menu">
      <Topo titulo="Moedas prontas" voltar={voltar} />
      <p className="suave">Cinco memecoins com logo, ficha, apresentação, perfis das redes e posts. Escolha uma, crie os perfis e lance com um toque.</p>
      {KITS.map((k) => (
        <button key={k.id} className="cartao" style={{ width: '100%', display: 'flex', gap: 14, alignItems: 'center', textAlign: 'left' }} onClick={() => { setSel(k); setAba('projeto'); window.scrollTo(0, 0); }}>
          <img src={`./kits/${k.id}.png`} alt="" style={{ width: 60, height: 60, borderRadius: 18, flexShrink: 0 }} />
          <span style={{ flex: 1, minWidth: 0 }}><b>{k.nome}</b> <span className="suave">${k.simbolo}</span><span className="pequeno suave" style={{ display: 'block', marginTop: 2 }}>{k.lema}</span></span>
          <span style={{ transform: 'rotate(180deg)', display: 'grid' }}><Icone n="voltar" t={18} cor="var(--suave)" /></span>
        </button>
      ))}
      <div className="cartao pequeno suave">Para lançar você precisa de: cerca de 0,25 SOL na carteira (rede + compra inicial) e uma chave grátis da Pinata (pinata.cloud → API Keys), que guarda a logo e a ficha da moeda.</div>
    </div>
  );
}
