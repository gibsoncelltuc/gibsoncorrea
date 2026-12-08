import { useEffect, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, Interruptor, Carregando, copiar, toast } from './comuns';
import {
  criarToken, custoEstimado, validar, meusTokens, info, meuSaldo, distribuir, queimar, criarMais, travarQuantidade, coletarTaxas,
  saldoSolRede, explorador, jsonMetadados, destinos, type Rede, type NovoToken, type TokenCriado, type InfoToken,
} from '../core/token';

const num = (v: number) => v.toLocaleString('pt-BR', { maximumFractionDigits: 6 });

export function MeuToken() {
  const { voltar } = useApp();
  const [rede, setRede] = useState<Rede>((localStorage.getItem('token_rede') as Rede) || 'devnet');
  const [tela, setTela] = useState<'lista' | 'criar' | 'painel'>(meusTokens().length ? 'lista' : 'criar');
  const [sel, setSel] = useState<TokenCriado | null>(null);
  const [lista, setLista] = useState(meusTokens());
  useEffect(() => { localStorage.setItem('token_rede', rede); }, [rede]);

  if (tela === 'criar') return <Criar rede={rede} setRede={setRede} voltar={() => (lista.length ? setTela('lista') : voltar())} criado={(t) => { setLista(meusTokens()); setSel(t); setTela('painel'); }} />;
  if (tela === 'painel' && sel) return <Painel t={sel} voltar={() => { setLista(meusTokens()); setTela('lista'); }} />;
  return (
    <div className="tela sem-menu">
      <Topo titulo="Meu token" voltar={voltar} />
      <button className="botao" onClick={() => setTela('criar')}><Icone n="cartao" /> Criar nova moeda</button>
      <h2>Minhas moedas criadas</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {lista.map((t) => (
          <button key={t.mint} className="item" onClick={() => { setSel(t); setTela('painel'); }}>
            <div style={{ width: 42, height: 42, borderRadius: 21, background: 'linear-gradient(135deg,var(--acento),var(--ouro))', display: 'grid', placeItems: 'center', fontWeight: 800, color: '#140f2e' }}>{t.simbolo.slice(0, 3)}</div>
            <div className="meio"><div className="nome">{t.nome} ({t.simbolo})</div><div className="sub">{num(t.quantidade)} · {t.rede === 'devnet' ? 'rede de teste' : 'rede principal'}{t.taxaBps ? ` · taxa ${(t.taxaBps / 100).toLocaleString('pt-BR')}%` : ''}</div></div>
            <Icone n="voltar" t={18} />
          </button>
        ))}
      </div>
    </div>
  );
}

function Criar({ rede, setRede, voltar, criado }: { rede: Rede; setRede: (r: Rede) => void; voltar: () => void; criado: (t: TokenCriado) => void }) {
  const { chaves, confirmar } = useApp();
  const [f, setF] = useState<NovoToken>({ nome: '', simbolo: '', descricao: '', imagem: '', decimais: 6, quantidade: 1_000_000_000, taxaBps: 0, travarQuantidade: true });
  const [custo, setCusto] = useState<number | null>(null);
  const [sol, setSol] = useState<number | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const [verJson, setVerJson] = useState(false);
  useEffect(() => {
    setSol(null); setCusto(null);
    saldoSolRede(chaves.sol.endereco, rede).then(setSol).catch(() => setSol(0));
    custoEstimado({ ...f, nome: f.nome || 'X', simbolo: f.simbolo || 'XX' }, rede).then(setCusto).catch(() => setCusto(null));
  }, [rede, f.taxaBps, f.descricao, f.imagem]);
  const erro = validar(f);
  const faltaSol = sol != null && custo != null && sol < custo;

  const criar = async () => {
    if (erro) return toast(erro);
    if (faltaSol) return toast(`Precisa de ${custo!.toLocaleString('pt-BR', { maximumFractionDigits: 4 })} SOL na ${rede === 'devnet' ? 'rede de teste' : 'carteira'}`);
    if (!(await confirmar(`Criar ${f.nome} (${f.simbolo}) na ${rede === 'devnet' ? 'rede de teste' : 'rede principal'}`))) return;
    setOcupado(true);
    try { const t = await criarToken(f, chaves.sol.priv, rede); toast('Moeda criada!'); criado(t); }
    catch (e) { toast('Não criou: ' + (e as Error).message.slice(0, 140)); }
    setOcupado(false);
  };

  return (
    <div className="tela sem-menu">
      <Topo titulo="Criar minha moeda" voltar={voltar} />
      <div className="chips">
        <button className={'chip' + (rede === 'devnet' ? ' ativo' : '')} onClick={() => setRede('devnet')}>Treino (grátis)</button>
        <button className={'chip' + (rede === 'mainnet' ? ' ativo' : '')} onClick={() => setRede('mainnet')}>Valendo (real)</button>
      </div>
      {rede === 'devnet' && (
        <div className="cartao destaque pequeno">
          Na rede de teste tudo é de mentira e grátis: ótimo para treinar. Pegue SOL de teste em <b>faucet.solana.com</b> colando o seu endereço:
          <button className="botao secundario" style={{ marginTop: 8, minHeight: 44 }} onClick={() => copiar(chaves.sol.endereco)}><Icone n="copiar" t={18} /> Copiar meu endereço</button>
          <a className="botao secundario" style={{ marginTop: 8, minHeight: 44, textDecoration: 'none' }} href="https://faucet.solana.com/" target="_blank" rel="noreferrer">Abrir faucet.solana.com</a>
        </div>
      )}
      <div className="campo"><label>Nome da moeda</label><input className="entrada" maxLength={32} value={f.nome} onChange={(e) => setF({ ...f, nome: e.target.value })} placeholder="Ex.: Gibson Coin" /></div>
      <div className="campo"><label>Símbolo (2 a 10 letras)</label><input className="entrada" maxLength={10} value={f.simbolo} onChange={(e) => setF({ ...f, simbolo: e.target.value.toUpperCase().replace(/[^A-Z0-9]/g, '') })} placeholder="Ex.: GIB" /></div>
      <div className="campo"><label>Descrição</label><input className="entrada" maxLength={200} value={f.descricao} onChange={(e) => setF({ ...f, descricao: e.target.value })} placeholder="Do que se trata a moeda" /></div>
      <div className="campo"><label>Link da imagem (logo)</label><input className="entrada" value={f.imagem} onChange={(e) => setF({ ...f, imagem: e.target.value.trim() })} placeholder="https://… (png ou jpg)" /></div>
      <div style={{ display: 'flex', gap: 10 }}>
        <div className="campo" style={{ flex: 2 }}><label>Quantidade total</label><input className="entrada" inputMode="numeric" value={f.quantidade ? f.quantidade.toLocaleString('pt-BR') : ''} onChange={(e) => setF({ ...f, quantidade: Number(e.target.value.replace(/\D/g, '')) || 0 })} /></div>
        <div className="campo" style={{ flex: 1 }}><label>Casas decimais</label><input className="entrada" inputMode="numeric" value={f.decimais} onChange={(e) => setF({ ...f, decimais: Math.min(9, Number(e.target.value.replace(/\D/g, '')) || 0) })} /></div>
      </div>
      <div className="cartao">
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <div style={{ flex: 1 }}><b>Quantidade fixa para sempre</b><div className="pequeno suave">Ninguém (nem você) cria mais moedas depois. Investidor confia mais.</div></div>
          <Interruptor ligado={f.travarQuantidade} mudar={(x) => setF({ ...f, travarQuantidade: x })} />
        </div>
        <div className="campo" style={{ marginTop: 12, marginBottom: 0 }}>
          <label>Taxa automática em cada transferência (vai para você)</label>
          <div className="chips" style={{ marginBottom: 0 }}>{[0, 50, 100, 200, 500].map((b) => <button key={b} className={'chip' + (f.taxaBps === b ? ' ativo' : '')} onClick={() => setF({ ...f, taxaBps: b })}>{b ? `${(b / 100).toLocaleString('pt-BR')}%` : 'Sem'}</button>)}</div>
          {!!f.taxaBps && <div className="pequeno suave" style={{ marginTop: 6 }}>Algumas corretoras e investidores evitam moedas com taxa. Use com moderação.</div>}
        </div>
      </div>
      <div className="cartao pequeno">
        <div className="linha-info"><span className="suave">Custo para criar</span><b>{custo != null ? `≈ ${custo.toLocaleString('pt-BR', { maximumFractionDigits: 4 })} SOL` : '…'}</b></div>
        <div className="linha-info"><span className="suave">Seu SOL {rede === 'devnet' ? '(teste)' : ''}</span><b className={faltaSol ? 'vermelho' : ''}>{sol != null ? num(sol) : '…'}</b></div>
        <div className="linha-info"><span className="suave">Poder de congelar carteiras</span><b className="alta">desligado (mais confiança)</b></div>
      </div>
      <button className="botao" disabled={ocupado || !!erro} onClick={criar}>{ocupado ? <><span className="carregando" /> Criando na blockchain…</> : erro ? erro : `Criar ${f.simbolo || 'moeda'}`}</button>
      <button className="botao secundario" style={{ marginTop: 8 }} onClick={() => setVerJson(true)}>Ver ficha técnica (JSON de metadados)</button>
      <Folha aberta={verJson} fechar={() => setVerJson(false)} titulo="Ficha técnica">
        <pre className="pequeno" style={{ whiteSpace: 'pre-wrap', background: 'var(--fundo)', padding: 12, borderRadius: 12 }}>{jsonMetadados(f)}</pre>
        <p className="pequeno suave">Nome, símbolo, descrição e imagem já ficam gravados dentro da própria moeda. Se quiser, hospede este JSON e use o link como "uri" para sites que pedem o padrão antigo.</p>
        <button className="botao" onClick={() => copiar(jsonMetadados(f))}>Copiar</button>
      </Folha>
    </div>
  );
}

function Painel({ t, voltar }: { t: TokenCriado; voltar: () => void }) {
  const { chaves, confirmar } = useApp();
  const [i, setI] = useState<InfoToken | null>(null);
  const [saldo, setSaldo] = useState<number | null>(null);
  const [acao, setAcao] = useState<'' | 'distribuir' | 'queimar' | 'criar'>('');
  const [entrada, setEntrada] = useState('');
  const [ocupado, setOcupado] = useState(false);
  const [erro, setErro] = useState('');
  const ler = () => {
    setErro('');
    info(t.mint, t.rede).then(setI).catch(() => setErro('Não consegui ler a moeda na rede agora.'));
    meuSaldo(t.mint, chaves.sol.endereco, t.rede).then(setSaldo);
  };
  useEffect(ler, []);
  const fazer = async (titulo: string, f: () => Promise<unknown>) => {
    if (!(await confirmar(titulo))) return;
    setOcupado(true);
    try { await f(); toast('Feito!'); setAcao(''); setEntrada(''); ler(); } catch (e) { toast('Não deu: ' + (e as Error).message.slice(0, 140)); }
    setOcupado(false);
  };
  const linhas = entrada.split('\n').map((l) => l.trim().split(/[\s,;]+/)).filter((p) => p[0]).map((p) => ({ para: p[0], qtd: Number((p[1] || '').replace(',', '.')) }));
  const linhasOk = linhas.length > 0 && linhas.every((l) => l.para.length >= 32 && l.qtd > 0);
  const totalDist = linhas.reduce((s, l) => s + (l.qtd || 0), 0);

  return (
    <div className="tela sem-menu">
      <Topo titulo={`${t.nome}`} voltar={voltar} />
      <div className="cartao destaque">
        <div className="pequeno suave">{t.rede === 'devnet' ? 'Rede de teste' : 'Rede principal Solana'} · {t.simbolo}</div>
        <div style={{ fontSize: 26, fontWeight: 800 }}>{saldo != null ? num(saldo) : '…'} <span style={{ fontSize: 16 }}>na sua carteira</span></div>
        {i && <div className="pequeno">Em circulação: {num(i.emCirculacao)}</div>}
        <button className="pequeno" style={{ marginTop: 8, color: 'var(--acento-texto)', fontWeight: 700, wordBreak: 'break-all', textAlign: 'left' }} onClick={() => copiar(t.mint)}>Endereço da moeda: {t.mint} (copiar)</button>
      </div>
      {erro && <div className="cartao aviso">{erro}</div>}
      {!i && !erro && <Carregando />}
      {i && (
        <div className="cartao pequeno">
          <div className="linha-info"><span className="suave">Pode criar mais?</span><b className={i.podeCriarMais ? 'vermelho' : 'alta'}>{i.podeCriarMais ? 'sim (você ainda pode)' : 'não, quantidade fixa'}</b></div>
          <div className="linha-info"><span className="suave">Pode congelar carteiras?</span><b className={i.podeCongelar ? 'vermelho' : 'alta'}>{i.podeCongelar ? 'sim' : 'não'}</b></div>
          <div className="linha-info"><span className="suave">Taxa automática</span><b>{t.taxaBps ? `${(t.taxaBps / 100).toLocaleString('pt-BR')}% por transferência` : 'sem taxa'}</b></div>
        </div>
      )}
      <div className="grade-acoes">
        <button className="botao secundario" onClick={() => setAcao('distribuir')}><Icone n="pessoas" t={18} /> Distribuir</button>
        <button className="botao secundario" onClick={() => setAcao('queimar')}><Icone n="fogo" t={18} /> Queimar</button>
        {i?.podeCriarMais && <button className="botao secundario" onClick={() => setAcao('criar')}><Icone n="receber" t={18} /> Criar mais</button>}
        {i?.podeCriarMais && <button className="botao secundario" disabled={ocupado} onClick={() => fazer('Travar a quantidade para sempre (não dá para desfazer)', () => travarQuantidade(t.mint, chaves.sol.priv, t.rede))}><Icone n="cadeado" t={18} /> Travar</button>}
        {!!t.taxaBps && <button className="botao secundario" disabled={ocupado || !destinos(t.mint).length} onClick={() => fazer(`Coletar as taxas retidas de ${destinos(t.mint).length} carteiras`, () => coletarTaxas(t.mint, chaves.sol.priv, t.rede))}><Icone n="baixar" t={18} /> Coletar taxas</button>}
        <a className="botao secundario" style={{ textDecoration: 'none' }} href={explorador('token', t.mint, t.rede)} target="_blank" rel="noreferrer"><Icone n="externo" t={18} /> Ver na rede</a>
      </div>

      <h2>Próximos passos para a moeda ter preço</h2>
      <div className="cartao pequeno">
        <ol style={{ paddingLeft: 18, margin: 0, lineHeight: 1.6 }}>
          <li><b>Criar a pool de liquidez</b> (moeda + SOL ou USDC): é o que permite qualquer pessoa comprar e vender. {t.rede === 'mainnet' ? <a href="https://raydium.io/liquidity/create-pool/" target="_blank" rel="noreferrer" className="alta">Abrir a Raydium</a> : 'Na rede principal o botão abre a Raydium.'}</li>
          <li><b>Travar a liquidez</b> (ou queimar o recibo da pool): prova que você não vai fugir com o dinheiro. A Vyx dá nota maior para isso.</li>
          <li><b>Comunidade</b>: X, Telegram e Discord no Navegador do Vortyx; use "Distribuir" para prêmios e para o jogo.</li>
          <li><b>Listagem</b>: depois de ter pool, a moeda aparece sozinha na DexScreener, Jupiter e Birdeye.</li>
        </ol>
        <p className="suave" style={{ marginBottom: 0 }}>Lançar moeda para o público pode ter regras da CVM se for prometido lucro. Nunca prometa rendimento.</p>
      </div>

      <Folha aberta={acao === 'distribuir'} fechar={() => setAcao('')} titulo="Distribuir para várias carteiras">
        <p className="pequeno suave">Um por linha: endereço e quantidade. Serve para prêmios, airdrop da comunidade, equipe e o jogo.</p>
        <textarea className="entrada" rows={6} value={entrada} onChange={(e) => setEntrada(e.target.value)} placeholder={'EnderecoSolana1 1000\nEnderecoSolana2 500'} />
        <div className="pequeno suave" style={{ margin: '6px 0' }}>{linhas.length} carteiras · total {num(totalDist)} {t.simbolo}{t.taxaBps ? ` · cada uma recebe ${(100 - t.taxaBps / 100).toLocaleString('pt-BR')}% (taxa)` : ''}</div>
        <button className="botao" disabled={ocupado || !linhasOk} onClick={() => fazer(`Enviar ${num(totalDist)} ${t.simbolo} para ${linhas.length} carteiras`, () => distribuir(t.mint, t.decimais, linhas, chaves.sol.priv, t.rede))}>{ocupado ? <span className="carregando" /> : 'Enviar'}</button>
      </Folha>
      <Folha aberta={acao === 'queimar' || acao === 'criar'} fechar={() => setAcao('')} titulo={acao === 'queimar' ? 'Queimar (tirar de circulação)' : 'Criar mais moedas'}>
        <input className="valor-grande" inputMode="decimal" value={entrada} onChange={(e) => setEntrada(e.target.value)} placeholder="0" />
        <button className="botao" disabled={ocupado || !(Number(entrada.replace(',', '.')) > 0)} onClick={() => {
          const q = Number(entrada.replace(',', '.'));
          return acao === 'queimar' ? fazer(`Queimar ${num(q)} ${t.simbolo} para sempre`, () => queimar(t.mint, t.decimais, q, chaves.sol.priv, t.rede))
            : fazer(`Criar mais ${num(q)} ${t.simbolo}`, () => criarMais(t.mint, t.decimais, q, chaves.sol.priv, t.rede));
        }}>{ocupado ? <span className="carregando" /> : 'Confirmar'}</button>
      </Folha>
    </div>
  );
}
