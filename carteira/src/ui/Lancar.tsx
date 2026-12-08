import { useMemo, useState } from 'react';
import { Keypair } from '@solana/web3.js';
import { useApp } from './contexto';
import { Icone, Topo, toast, copiar } from './comuns';
import { simular, lancar, subirMetadadosPinata, subirImagemPinata, subirFichaPinata, linkPlataforma, type Simulacao } from '../core/lancamento';
import { fichaKit, type Kit } from '../core/kits';
import { conexao, saldoSolRede, explorador, type TokenCriado } from '../core/token';

const usd = (v: number) => 'US$ ' + Math.round(v).toLocaleString('pt-BR');
const NIVEIS = [{ n: 'Fraco', v: 0.1, d: 'sem comunidade' }, { n: 'Normal', v: 0.3, d: 'alguns grupos' }, { n: 'Forte', v: 0.6, d: 'comunidade ativa' }, { n: 'Viral', v: 1, d: 'influenciadores' }];

export function Lancar({ kit }: { kit?: Kit } = {}) {
  const { voltar, chaves, confirmar, abrir } = useApp();
  const [aba, setAba] = useState<'simular' | 'lancar' | 'captar'>(kit ? 'lancar' : 'simular');
  // simulador
  const [dev, setDev] = useState(0.5);
  const [nivel, setNivel] = useState(0.3);
  const [sim, setSim] = useState<Simulacao | null>(null);
  const rodar = () => setTimeout(() => setSim(simular({ devSol: dev, interesse: nivel, solUsd: 150, rodadas: 500 })), 10);
  const maxM = useMemo(() => Math.max(1, ...(sim?.exemplo || []).map((x) => x.mcapUsd)), [sim]);
  // lançamento real
  const [f, setF] = useState({ nome: kit?.nome || '', simbolo: kit?.simbolo || '', descricao: kit?.descricao || '', imagem: '', site: '', x: '', telegram: '', uri: '', jwt: localStorage.getItem('pinata_jwt') || '', devSol: kit ? String(kit.devSol) : '0.1', plataforma: 'pump' as 'pump' | 'bonk' });
  const [ocupado, setOcupado] = useState(false);
  const [feito, setFeito] = useState<{ mint: string; assinatura: string } | null>(null);
  const pronto = f.nome.trim().length >= 2 && /^[A-Z0-9]{2,10}$/.test(f.simbolo) && (f.uri.startsWith('https://') || (f.jwt.length > 20 && (!!kit || f.imagem.startsWith('https://'))));

  const lancarAgora = async () => {
    const dv = Number(f.devSol.replace(',', '.'));
    if (!(dv >= 0)) return toast('Compra inicial inválida');
    const sol = await saldoSolRede(chaves.sol.endereco, 'mainnet').catch(() => 0);
    if (sol < dv + 0.03) return toast(`Precisa de pelo menos ${(dv + 0.03).toFixed(2).replace('.', ',')} SOL na carteira (você tem ${sol.toFixed(3).replace('.', ',')})`);
    if (!(await confirmar(`Lançar ${f.simbolo} na ${f.plataforma === 'pump' ? 'pump.fun' : 'letsbonk.fun'} comprando ${dv} SOL`))) return;
    setOcupado(true);
    try {
      let uri = f.uri.trim();
      if (!uri && kit) {
        localStorage.setItem('pinata_jwt', f.jwt.trim());
        const img = f.imagem.startsWith('https://') ? f.imagem : await subirImagemPinata(f.jwt, await (await fetch(`./kits/${kit.id}.png`)).blob(), `${kit.simbolo}.png`);
        uri = await subirFichaPinata(f.jwt, { ...fichaKit(kit, img, { site: f.site, x: f.x, telegram: f.telegram }), name: f.nome.trim(), symbol: f.simbolo, description: f.descricao }, `${f.simbolo}.json`);
      }
      if (!uri) { localStorage.setItem('pinata_jwt', f.jwt.trim()); uri = await subirMetadadosPinata(f.jwt, { nome: f.nome, simbolo: f.simbolo, descricao: f.descricao, imagem: f.imagem, site: f.site, x: f.x, telegram: f.telegram }); }
      const r = await lancar({ nome: f.nome.trim(), simbolo: f.simbolo, uri, devSol: dv, plataforma: f.plataforma }, Keypair.fromSeed(chaves.sol.priv), conexao('mainnet'));
      const lista: TokenCriado[] = JSON.parse(localStorage.getItem('meus_tokens') || '[]');
      lista.unshift({ mint: r.mint, rede: 'mainnet', nome: f.nome.trim(), simbolo: f.simbolo, decimais: 6, quantidade: 1e9, assinatura: r.assinatura, t: Date.now(), travado: true, taxaBps: 0 });
      localStorage.setItem('meus_tokens', JSON.stringify(lista));
      setFeito(r); toast('Moeda lançada!');
    } catch (e) { toast('Não lançou: ' + (e as Error).message.slice(0, 160)); }
    setOcupado(false);
  };

  return (
    <div className="tela sem-menu">
      <Topo titulo="Lançar moeda" voltar={voltar} />
      <div className="chips">
        <button className={'chip' + (aba === 'simular' ? ' ativo' : '')} onClick={() => setAba('simular')}>Simular</button>
        <button className={'chip' + (aba === 'lancar' ? ' ativo' : '')} onClick={() => setAba('lancar')}>Lançar</button>
        <button className={'chip' + (aba === 'captar' ? ' ativo' : '')} onClick={() => setAba('captar')}>Captar</button>
      </div>

      {aba === 'simular' && (
        <>
          <div className="cartao pequeno">Treine antes de gastar: o simulador usa a mesma matemática da curva de lançamento da pump.fun (1 bilhão de moedas, 793 milhões à venda, forma a pool com cerca de 85 SOL) e roda 500 lançamentos com compradores e vendedores aleatórios.</div>
          <div className="campo"><label>Sua compra inicial (dev buy)</label>
            <div className="chips">{[0, 0.5, 1, 3].map((v) => <button key={v} className={'chip' + (dev === v ? ' ativo' : '')} onClick={() => setDev(v)}>{v ? `${String(v).replace('.', ',')} SOL` : 'Nenhuma'}</button>)}</div></div>
          <div className="campo"><label>Força da divulgação</label>
            <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8 }}>{NIVEIS.map((x) => (
              <button key={x.v} className="cartao" style={{ margin: 0, textAlign: 'left', border: nivel === x.v ? '1px solid var(--acento)' : undefined }} onClick={() => setNivel(x.v)}><b>{x.n}</b><div className="pequeno suave">{x.d}</div></button>))}</div></div>
          <button className="botao" onClick={rodar}><Icone n="robo" t={20} /> Simular 500 lançamentos</button>
          {sim && (
            <div className="cartao" style={{ marginTop: 12 }}>
              <div className="linha-info"><span className="suave">Formaram a pool (vão para a corretora)</span><b className={sim.formou > 0.3 ? 'alta' : sim.formou > 0 ? '' : 'vermelho'}>{(sim.formou * 100).toFixed(0)}%</b></div>
              <div className="linha-info"><span className="suave">Arrecadado em média</span><b>{sim.arrecadadoMedio.toFixed(1).replace('.', ',')} SOL ({usd(sim.arrecadadoMedio * 150)})</b></div>
              <div className="linha-info"><span className="suave">Valor de mercado médio no fim</span><b>{usd(sim.mcapMedioUsd)}</b></div>
              <svg viewBox="0 0 300 90" style={{ width: '100%', height: 90, marginTop: 8 }}>
                <polyline fill="none" stroke="#8b6cff" strokeWidth="2" points={sim.exemplo.map((p, i) => `${(i / Math.max(1, sim.exemplo.length - 1)) * 300},${88 - (p.mcapUsd / maxM) * 84}`).join(' ')} />
              </svg>
              <div className="pequeno suave">Um dos lançamentos simulados (valor de mercado ao longo do tempo).</div>
              <p className="pequeno" style={{ marginBottom: 0 }}>Na vida real só cerca de <b>1% das moedas</b> da pump.fun formam a pool (estudo acadêmico de 2026). O que decide é comunidade e divulgação antes do lançamento, não a ferramenta.</p>
            </div>
          )}
        </>
      )}

      {aba === 'lancar' && (feito ? (
        <div className="cartao destaque">
          <b>{f.simbolo} lançada na {f.plataforma === 'pump' ? 'pump.fun' : 'letsbonk.fun'}!</b>
          <button className="pequeno link" style={{ display: 'block', wordBreak: 'break-all', textAlign: 'left', margin: '8px 0' }} onClick={() => copiar(feito.mint)}>Endereço: {feito.mint} (copiar)</button>
          <a className="botao" style={{ textDecoration: 'none' }} href={linkPlataforma(feito.mint, f.plataforma)} target="_blank" rel="noreferrer">Abrir a página da moeda</a>
          <a className="botao secundario" style={{ textDecoration: 'none' }} href={explorador('tx', feito.assinatura, 'mainnet')} target="_blank" rel="noreferrer">Ver a transação</a>
          <button className="botao secundario" onClick={() => abrir('comunidade')}>Divulgar e criar comunidade</button>
        </div>
      ) : (
        <>
          <div className="cartao pequeno">Lança direto na <b>pump.fun</b> ou na <b>letsbonk.fun</b> (Raydium). A moeda nasce com 1 bilhão de unidades, sem dono poder criar mais nem congelar, e qualquer pessoa já pode comprar. Quando a curva enche (~85 SOL), ela vai sozinha para a pool da PumpSwap/Raydium e aparece na DexScreener e na Jupiter. Assinado no seu celular; a ponte é a PumpPortal (cobra 0,5% da compra inicial).</div>
          <div className="chips">
            <button className={'chip' + (f.plataforma === 'pump' ? ' ativo' : '')} onClick={() => setF({ ...f, plataforma: 'pump' })}>pump.fun</button>
            <button className={'chip' + (f.plataforma === 'bonk' ? ' ativo' : '')} onClick={() => setF({ ...f, plataforma: 'bonk' })}>letsbonk.fun</button>
          </div>
          <div className="campo"><label>Nome</label><input className="entrada" maxLength={32} value={f.nome} onChange={(e) => setF({ ...f, nome: e.target.value })} placeholder="Ex.: Gibson Game" /></div>
          <div className="campo"><label>Símbolo</label><input className="entrada" maxLength={10} value={f.simbolo} onChange={(e) => setF({ ...f, simbolo: e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, '') })} placeholder="Ex.: GGAME" /></div>
          <div className="campo"><label>Descrição</label><input className="entrada" maxLength={300} value={f.descricao} onChange={(e) => setF({ ...f, descricao: e.target.value })} placeholder="O que é o projeto (sem prometer lucro)" /></div>
          {kit ? (
            <div className="cartao" style={{ display: 'flex', gap: 12, alignItems: 'center' }}><img src={`./kits/${kit.id}.png`} alt="" style={{ width: 56, height: 56, borderRadius: 16 }} /><span className="pequeno"><b>Logo pronta</b><br /><span className="suave">Vai junto para o IPFS na hora de lançar.</span></span></div>
          ) : (
            <div className="campo"><label>Link da imagem (logo)</label><input className="entrada" value={f.imagem} onChange={(e) => setF({ ...f, imagem: e.target.value.trim() })} placeholder="https://…" /></div>
          )}
          <div className="campo"><label>Site, X e Telegram (opcionais)</label>
            <input className="entrada" value={f.site} onChange={(e) => setF({ ...f, site: e.target.value.trim() })} placeholder="https://seusite" style={{ marginBottom: 8 }} />
            <input className="entrada" value={f.x} onChange={(e) => setF({ ...f, x: e.target.value.trim() })} placeholder="https://x.com/…" style={{ marginBottom: 8 }} />
            <input className="entrada" value={f.telegram} onChange={(e) => setF({ ...f, telegram: e.target.value.trim() })} placeholder="https://t.me/…" /></div>
          <div className="cartao pequeno">
            <b>Ficha da moeda (metadados)</b>: a pump.fun não aceita mais envio direto. Escolha um:
            <div className="campo" style={{ marginTop: 8 }}><label>Chave grátis da Pinata (pinata.cloud → API Keys → JWT)</label><input className="entrada" value={f.jwt} onChange={(e) => setF({ ...f, jwt: e.target.value.trim() })} placeholder="eyJ…" autoCapitalize="none" /></div>
            <div className="campo" style={{ marginBottom: 0 }}><label>ou cole o link do JSON pronto</label><input className="entrada" value={f.uri} onChange={(e) => setF({ ...f, uri: e.target.value.trim() })} placeholder="https://…/metadata.json" autoCapitalize="none" /></div>
          </div>
          <div className="campo"><label>Sua compra inicial em SOL (dev buy)</label><input className="entrada" inputMode="decimal" value={f.devSol} onChange={(e) => setF({ ...f, devSol: e.target.value })} /></div>
          <div className="pequeno suave" style={{ marginBottom: 8 }}>Custo: cerca de 0,02 SOL de rede + a compra inicial. Compra inicial grande assusta investidor (parece que o dono vai vender).</div>
          <button className="botao" disabled={!pronto || ocupado} onClick={lancarAgora}>{ocupado ? <><span className="carregando" /> Lançando…</> : pronto ? `Lançar ${f.simbolo}` : kit ? 'Cole a chave da Pinata acima para lançar' : 'Preencha nome, símbolo e a ficha'}</button>
        </>
      ))}

      {aba === 'captar' && (
        <>
          <div className="cartao destaque pequeno">
            <b>Captar dinheiro para o game: o caminho que não dá problema</b>
            <ol style={{ paddingLeft: 18, lineHeight: 1.6, marginBottom: 0 }}>
              <li><b>Moeda de utilidade, não investimento.</b> A moeda serve dentro do game (itens, prêmios, entrada em torneio). Se você promete lucro, dividendos ou "valorização", a CVM pode tratar como valor mobiliário (Parecer 40), e aí precisa de registro.</li>
              <li><b>Comunidade primeiro.</b> X, Telegram e Discord com o game aparecendo (vídeos, demo jogável) antes do lançamento. É isso que faz a curva encher.</li>
              <li><b>Lance com compra inicial pequena</b> e mostre a sua carteira publicamente. Travar ou queimar a liquidez aumenta a confiança.</li>
              <li><b>Tesouraria transparente</b>: separe uma carteira só do projeto e mostre os gastos. A taxa de criador da pump.fun vai para você em cada negociação.</li>
              <li><b>Para captar como investimento de verdade</b> (sócios que esperam retorno): use uma plataforma de crowdfunding autorizada pela CVM (Resolução 88, até R$ 15 milhões por ano). Dá para combinar: crowdfunding para o estúdio, moeda para a economia do game.</li>
            </ol>
          </div>
          <div className="cartao pequeno">
            <b>Rede própria (blockchain só sua)?</b>
            <p style={{ marginBottom: 6 }}>Dá para criar, mas não vale a pena agora: uma rede própria (Arbitrum Orbit, OP Stack, Polygon CDK) custa a partir de ~US$ 250/mês só para teste e milhares por mês em produção, e começa vazia: sem investidores, sem corretoras, sem liquidez. Rede privada grátis serve só para treino.</p>
            <p style={{ margin: 0 }}><b>Melhor caminho:</b> lançar na Solana (onde estão o dinheiro e as corretoras de memecoin) e, se o game crescer muito, migrar depois. Servidor grátis para o game: Cloudflare Workers ou Oracle Cloud Always Free.</p>
          </div>
        </>
      )}
    </div>
  );
}
