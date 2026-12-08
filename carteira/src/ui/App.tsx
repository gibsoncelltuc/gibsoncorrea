import { useCallback, useContext, useEffect, useMemo, useRef, useState } from 'react';
import { existeCofre, abrirComSenha, abrirComBiometria, infoBiometria, type Sessao } from '../core/cofre';
import { lerSegredo } from '../core/bio';
import { derivarChaves } from '../core/keys';
import { confere } from '../core/totp';
import { carregarPosicoes, alertas, salvarAlertas, type Posicao } from '../core/carteira';
import { precos, brl } from '../core/mercado';
import { Contexto, type Aba, type Ctx, type Sub } from './contexto';
import { Boas, Desbloquear } from './Entrada';
import { Inicio, Receber, Enviar, Ativo } from './Inicio';
import { Mercado, DetalheMoeda, DetalheToken } from './Mercado';
import { Trocar } from './Trocar';
import { Noticias } from './Noticias';
import { Arbitragem } from './Arbitragem';
import { Vyx } from './Vyx';
import { MeuToken } from './MeuToken';
import { Privacidade } from './Privacidade';
import { Jogo } from './Jogo';
import { Bot } from './Bot';
import { Lancar } from './Lancar';
import { MoedasProntas } from './MoedasProntas';
import { Comunidade } from './Comunidade';
import { Assistente } from './Assistente';
import { Scalp } from './Scalp';
import { Divulgar } from './Divulgar';
import { infoMints } from '../core/sol';
import { Taxas } from './Taxas';
import { contas as contasRobo, iniciarRobo } from '../core/bot';
import { Mais, Seguranca, Recuperacao, Contatos, Instalar, Sobre, Apagar } from './Mais';
import { Pix, Cartao } from './Pix';
import { Pagar, Cobrar, PARCEIROS } from './Pagar';
import { Financas } from './Financas';
import { CriarKit } from './Kit';
import { Icone, Folha, Senha, Toasts, Topo, toast } from './comuns';
import type { Moeda } from '../core/redes';
import type { InfoToken } from '../core/sol';

export default function App() {
  const [fase, setFase] = useState<'boas' | 'trancado' | 'aberto'>(existeCofre() ? 'trancado' : 'boas');
  const [sessao, setSessao] = useState<Sessao | null>(null);

  const entrar = (s: Sessao) => { setSessao(s); setFase('aberto'); };
  const bloquear = useCallback(() => { setSessao(null); setFase(existeCofre() ? 'trancado' : 'boas'); }, []);

  return (
    <>
      {fase === 'boas' && <Boas pronto={entrar} />}
      {fase === 'trancado' && <Desbloquear pronto={entrar} recomecar={() => setFase('boas')} />}
      {fase === 'aberto' && sessao && <Aberto sessao={sessao} bloquear={bloquear} />}
      <Toasts />
    </>
  );
}

function Aberto({ sessao, bloquear }: { sessao: Sessao; bloquear: () => void }) {
  const chaves = useMemo(() => derivarChaves(sessao.dados.frase), [sessao]);
  // O robô demo continua rodando com o app aberto se alguma conta estiver ligada
  useEffect(() => { if (contasRobo().some((c) => c.ligado)) iniciarRobo(); }, []);
  const end = useMemo(() => ({ btc: chaves.btc.endereco, evm: chaves.evm.endereco, sol: chaves.sol.endereco }), [chaves]);
  const [posicoes, setPosicoes] = useState<Posicao[] | null>(null);
  const [dolar, setDolar] = useState(5.5);
  const [falhas, setFalhas] = useState(0);
  const [atualizando, setAtualizando] = useState(false);
  const [esconder, setEsconderE] = useState(localStorage.getItem('esconder') === '1');
  const [aba, setAba] = useState<Aba>('inicio');
  const [pilha, setPilha] = useState<Sub[]>([]);

  const carregar = useCallback(async () => {
    setAtualizando(true);
    try {
      const r = await carregarPosicoes(end);
      setPosicoes(r.lista);
      setDolar(r.dolar);
      setFalhas(r.falhas);
    } finally {
      setAtualizando(false);
    }
  }, [end]);

  useEffect(() => {
    carregar();
    const t = setInterval(carregar, 60_000);
    return () => clearInterval(t);
  }, [carregar]);

  // Trancar sozinho
  const ultimo = useRef(Date.now());
  useEffect(() => {
    const mexeu = () => { ultimo.current = Date.now(); };
    const minutos = () => Number(localStorage.getItem('trancar_min') || '3') * 60_000;
    const t = setInterval(() => { if ((window as unknown as { __roboVigia?: boolean }).__roboVigia) ultimo.current = Date.now(); else if (Date.now() - ultimo.current > minutos()) bloquear(); }, 10_000);
    let saiu = 0;
    const vis = () => {
      if (document.hidden) saiu = Date.now();
      else if (saiu && Date.now() - saiu > minutos()) bloquear();
    };
    ['pointerdown', 'keydown', 'scroll'].forEach((e) => window.addEventListener(e, mexeu, { passive: true }));
    document.addEventListener('visibilitychange', vis);
    return () => {
      clearInterval(t);
      ['pointerdown', 'keydown', 'scroll'].forEach((e) => window.removeEventListener(e, mexeu));
      document.removeEventListener('visibilitychange', vis);
    };
  }, [bloquear]);

  // Alertas de preço
  useEffect(() => {
    const checar = async () => {
      const l = alertas();
      if (!l.length) return;
      const p = await precos(l.map((a) => a.gecko)).catch(() => null);
      if (!p) return;
      const restam = l.filter((a) => {
        const v = p[a.gecko]?.brl;
        if (v == null) return true;
        const bateu = a.acima ? v >= a.preco : v <= a.preco;
        if (bateu) {
          const msg = `${a.nome} ${a.acima ? 'subiu para' : 'caiu para'} ${brl(v)}`;
          toast('🔔 ' + msg);
          if (typeof Notification !== 'undefined' && Notification.permission === 'granted') {
            navigator.serviceWorker?.ready.then((r) => r.showNotification('Vortyx', { body: msg, icon: './icone-192.png' })).catch(() => new Notification('Vortyx', { body: msg }));
          }
        }
        return !bateu;
      });
      if (restam.length !== l.length) salvarAlertas(restam);
    };
    checar();
    const t = setInterval(checar, 60_000);
    return () => clearInterval(t);
  }, []);

  // Confirmação (rosto/digital, código ou senha)
  const [pedido, setPedido] = useState<null | { titulo: string; modo: 'codigo' | 'senha'; ok: (v: boolean) => void }>(null);
  const [entradaConf, setEntradaConf] = useState('');
  const confirmar = useCallback(async (titulo: string): Promise<boolean> => {
    if (sessao.dados.totp) return new Promise((ok) => setPedido({ titulo, modo: 'codigo', ok }));
    const bio = infoBiometria();
    if (bio) {
      try {
        const s = await lerSegredo(bio.cred, bio.sal);
        if (s) { await abrirComBiometria(s); return true; }
      } catch { /* cai para senha */ }
    }
    return new Promise((ok) => setPedido({ titulo, modo: 'senha', ok }));
  }, [sessao]);
  const responder = async () => {
    if (!pedido) return;
    if (pedido.modo === 'codigo') {
      if (!confere(sessao.dados.totp!, entradaConf)) { toast('Código errado'); setEntradaConf(''); return; }
    } else {
      try { await abrirComSenha(entradaConf); } catch { toast('Senha errada'); setEntradaConf(''); return; }
    }
    pedido.ok(true);
    setPedido(null);
    setEntradaConf('');
  };
  const cancelarPedido = () => { pedido?.ok(false); setPedido(null); setEntradaConf(''); };

  const ctx: Ctx = {
    sessao, chaves, end, posicoes, dolar, atualizando, falhas, carregar, esconder,
    setEsconder: (v) => { setEsconderE(v); localStorage.setItem('esconder', v ? '1' : '0'); },
    abrir: (tela, dados) => { setPilha((p) => [...p, { tela, dados }]); window.scrollTo(0, 0); },
    voltar: () => setPilha((p) => p.slice(0, -1)),
    irAba: (a) => { setPilha([]); setAba(a); },
    bloquear, confirmar,
  };

  // link vindo do robô do Telegram ou da campanha: ?t=<endereço da moeda> abre a moeda direto (e guarda quem indicou)
  useEffect(() => {
    const q = new URLSearchParams(location.search), t = q.get('t'), ref = q.get('ref');
    if (ref && !localStorage.getItem('indicado_por')) localStorage.setItem('indicado_por', ref.slice(0, 32));
    if (!t || !/^[1-9A-HJ-NP-Za-km-z]{32,44}$/.test(t)) return;
    history.replaceState(null, '', location.pathname);
    infoMints([t]).then((l) => { if (l[0]) setPilha((p) => [...p, { tela: 'token', dados: l[0] }]); else toast('Moeda ainda não listada para troca. Tente em alguns minutos.'); }).catch(() => {});
  }, []);

  // Botão "voltar" do Android
  useEffect(() => {
    if (!pilha.length) return;
    history.pushState({ cofre: pilha.length }, '');
    const v = () => setPilha((p) => p.slice(0, -1));
    window.addEventListener('popstate', v);
    return () => window.removeEventListener('popstate', v);
  }, [pilha.length]);

  const topo = pilha[pilha.length - 1];
  let conteudo: JSX.Element;
  if (topo) {
    const d = topo.dados as never;
    switch (topo.tela) {
      case 'receber': conteudo = <Receber moeda={d as Moeda | undefined} />; break;
      case 'enviar': {
        const x = topo.dados as { moeda?: Moeda; para?: string } | Moeda | undefined;
        conteudo = x && 'para' in x ? <Enviar moeda={x.moeda} paraInicial={x.para} /> : <Enviar moeda={x as Moeda | undefined} />;
        break;
      }
      case 'ativo': conteudo = <Ativo p={d as Posicao} />; break;
      case 'pix': conteudo = <Pix />; break;
      case 'cartao': conteudo = <Cartao />; break;
      case 'moeda': conteudo = <DetalheMoeda id={d as string} />; break;
      case 'token': conteudo = <DetalheToken t={d as InfoToken} />; break;
      case 'trocar': {
        const x = topo.dados as Moeda | { comprar?: string } | undefined;
        conteudo = <Trocar inicial={x && 'chave' in x ? { vender: x.contrato || 'So11111111111111111111111111111111111111112' } : (x as { comprar?: string; limite?: number }) || {}} />;
        break;
      }
      case 'cobrar': conteudo = <Cobrar />; break;
      case 'financas': conteudo = <div><Topo titulo="" voltar={ctx.voltar} /><Financas /></div>; break;
      case 'noticias': conteudo = <div><Topo titulo="" voltar={ctx.voltar} /><Noticias /></div>; break;
      case 'parceiro': conteudo = <EscolherParceiro />; break;
      case 'arbitragem': conteudo = <Arbitragem />; break;
      case 'vyx': conteudo = <Vyx />; break;
      case 'meutoken': conteudo = <MeuToken />; break;
      case 'privacidade': conteudo = <Privacidade />; break;
      case 'jogo': conteudo = <Jogo />; break;
      case 'bot': conteudo = <Bot />; break;
      case 'lancar': conteudo = <Lancar kit={d} />; break;
      case 'prontas': conteudo = <MoedasProntas />; break;
      case 'comunidade': conteudo = <Comunidade />; break;
      case 'assistente': conteudo = <Assistente />; break;
      case 'scalp': conteudo = <Scalp />; break;
      case 'divulgar': conteudo = <Divulgar />; break;
      case 'taxas': conteudo = <Taxas />; break;
      case 'seguranca': conteudo = <Seguranca />; break;
      case 'recuperacao': conteudo = <Recuperacao />; break;
      case 'contatos': conteudo = <Contatos />; break;
      case 'instalar': conteudo = <Instalar />; break;
      case 'sobre': conteudo = <Sobre />; break;
      case 'apagar': conteudo = <Apagar />; break;
      case 'kit': conteudo = (
        <div className="tela sem-menu">
          <Topo titulo="Plano B: frase da memória" voltar={ctx.voltar} />
          <CriarKit frase={sessao.dados.frase} nome={sessao.dados.nome} pronto={ctx.voltar} />
        </div>
      ); break;
      default: conteudo = <Inicio />;
    }
  } else {
    conteudo = aba === 'inicio' ? <Inicio /> : aba === 'mercado' ? <Mercado /> : aba === 'pagar' ? <Pagar /> : aba === 'financas' ? <Financas /> : <Mais />;
  }

  const abas: [Aba, string, string][] = [['inicio', 'casa', 'Início'], ['mercado', 'grafico', 'Mercado'], ['pagar', 'qr', 'Pagar'], ['financas', 'carteira', 'Finanças'], ['mais', 'mais', 'Mais']];
  return (
    <Contexto.Provider value={ctx}>
      <div key={topo ? topo.tela + pilha.length : aba}>{conteudo}</div>
      {!topo && (
        <nav className="menu">
          {abas.map(([a, i, t]) => (
            <button key={a} className={(aba === a ? 'ativo' : '') + (a === 'pagar' ? ' central' : '')} onClick={() => { setAba(a); window.scrollTo(0, 0); }}>
              {a === 'pagar' ? <span className="bola-qr"><Icone n={i} t={28} /></span> : <Icone n={i} />}{t}
            </button>
          ))}
        </nav>
      )}
      <Folha aberta={!!pedido} fechar={cancelarPedido} titulo={pedido?.titulo}>
        {pedido?.modo === 'codigo' ? (
          <>
            <p className="suave">Digite o código de 6 dígitos do seu app autenticador.</p>
            <input className="valor-grande" inputMode="numeric" maxLength={6} autoFocus value={entradaConf} onChange={(e) => setEntradaConf(e.target.value.replace(/\D/g, ''))} placeholder="000000" />
          </>
        ) : (
          <Senha rotulo="Confirme com a sua senha" valor={entradaConf} mudar={setEntradaConf} auto />
        )}
        <button className="botao" onClick={responder} disabled={!entradaConf}>Confirmar</button>
        <button className="botao secundario" onClick={cancelarPedido}>Cancelar</button>
      </Folha>
    </Contexto.Provider>
  );
}

function EscolherParceiro() {
  const { voltar } = useContext(Contexto);
  const [sel, setSel] = useState(localStorage.getItem('parceiro') || 'bitget');
  return (
    <div className="tela sem-menu">
      <Topo titulo="Parceiro do Pix" voltar={voltar} />
      <p className="suave">Quem faz o Pix sair em reais é uma empresa autorizada. Escolha a que você usa; o Vortyx prepara o pagamento e anota tudo nas suas finanças.</p>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {PARCEIROS.map((p) => (
          <button key={p.id} className="item" onClick={() => { setSel(p.id); localStorage.setItem('parceiro', p.id); }}>
            <Icone n={sel === p.id ? 'check' : 'cartao'} cor={sel === p.id ? 'var(--acento-texto)' : undefined} />
            <div className="meio"><div className="nome">{p.nome}</div><div className="sub">{p.nota}</div></div>
          </button>
        ))}
      </div>
    </div>
  );
}
