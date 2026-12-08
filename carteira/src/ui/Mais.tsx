import { useEffect, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Interruptor, Folha, QR, copiar, toast, Senha } from './comuns';
import { biometriaDisponivel, registrarBiometria } from '../core/bio';
import { infoBiometria, apagarCofre, abrirComSenha } from '../core/cofre';
import { novoSegredo, linkApp, confere } from '../core/totp';
import { contatos, salvarContatos } from '../core/carteira';
import { REDES } from '../core/redes';
import { CriarKit } from './Kit';

export function Mais() {
  const { abrir, bloquear, sessao } = useApp();
  const Linha = ({ i, t, s, onClick, cor }: { i: string; t: string; s?: string; onClick: () => void; cor?: string }) => (
    <button className="item" onClick={onClick}>
      <Icone n={i} cor={cor} />
      <div className="meio"><div className="nome" style={{ color: cor }}>{t}</div>{s && <div className="sub">{s}</div>}</div>
      <span className="suave">›</span>
    </button>
  );
  return (
    <div className="tela">
      <Topo titulo="Mais" />
      <h2>Ganhar dinheiro</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        <Linha i="grafico" t="Vyx Scalp" s="Caça lançamentos de memecoin e faz scalp 24 h" onClick={() => abrir('scalp')} />
        <Linha i="fogo" t="IA Vyx: caçar memecoins" s="Levantamento ao vivo e ponto de entrada" onClick={() => abrir('vyx')} />
        <Linha i="carteira" t="Ganhar com taxas" s="Taxa de operação do app e robô do Telegram" onClick={() => abrir('taxas')} />
        <Linha i="robo" t="Robô em conta demo" s="US$ 1 mil, 5 mil e 10 mil por mercado" onClick={() => abrir('bot')} />
        <Linha i="troca" t="Radar de arbitragem" s="Diferença de preço entre corretoras" onClick={() => abrir('arbitragem')} />
      </div>
      <h2>Sua moeda</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        <Linha i="fogo" t="Moedas prontas" s="5 memecoins com logo, redes e posts" onClick={() => abrir('prontas')} />
        <Linha i="compartilhar" t="Lançar token" s="Simular ou lançar no pump.fun / bonk.fun" onClick={() => abrir('lancar')} />
        <Linha i="cartao" t="Meu token" s="Criar e gerenciar a sua moeda" onClick={() => abrir('meutoken')} />
        <Linha i="sino" t="Divulgação" s="Campanha pronta, perfis e postagem automática" onClick={() => abrir('divulgar')} />
        <Linha i="pessoas" t="Comunidade" s="Divulgar e mural descentralizado" onClick={() => abrir('comunidade')} />
        <Linha i="robo" t="Jogo Caça-Moedas" s="Prêmios pagos na sua moeda" onClick={() => abrir('jogo')} />
      </div>
      <h2>Dinheiro do dia a dia</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        <Linha i="pix" t="Pix ↔ cripto" s="Colocar e tirar dinheiro em reais" onClick={() => abrir('pix')} />
        <Linha i="pix" t="Parceiro do Pix" s="Quem liquida seus pagamentos Pix" onClick={() => abrir('parceiro')} />
        <Linha i="troca" t="Trocar moedas" s="Swap e ordem limite" onClick={() => abrir('trocar')} />
        <Linha i="cartao" t="Cartão para gastar" s="Usar cripto em compras" onClick={() => abrir('cartao')} />
        <Linha i="pessoas" t="Contatos" s="Endereços salvos" onClick={() => abrir('contatos')} />
        <Linha i="mic" t="Assistente de investimento" s="Converse por voz sobre o mercado" onClick={() => abrir('assistente')} />
        <Linha i="jornal" t="Notícias" s="O que está mexendo com o mercado" onClick={() => abrir('noticias')} />
      </div>
      <h2>Segurança</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        <Linha i="escudo" t="Segurança" s="Rosto/digital, código de 6 dígitos, senha" onClick={() => abrir('seguranca')} />
        <Linha i="chave" t="Recuperação" s="12 palavras e frase da memória" onClick={() => abrir('recuperacao')} />
        <Linha i="escudo" t="Navegador e privacidade" s="Redes sociais, Web3, anti-golpe, VPN" onClick={() => abrir('privacidade')} />
      </div>
      <h2>App</h2>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        <Linha i="baixar" t="Instalar no celular e no computador" onClick={() => abrir('instalar')} />
        <Linha i="info" t="Como o Vortyx protege você" onClick={() => abrir('sobre')} />
      </div>
      <div className="cartao" style={{ padding: '4px 14px' }}>
        <Linha i="cadeado" t="Trancar agora" onClick={bloquear} />
        <Linha i="lixo" t="Apagar carteira deste aparelho" cor="var(--vermelho)" onClick={() => abrir('apagar')} />
      </div>
      <p className="centro pequeno suave">Vortyx · {sessao.dados.nome || 'carteira pessoal'}</p>
    </div>
  );
}

export function Seguranca() {
  const { voltar, sessao, confirmar } = useApp();
  const [bio, setBio] = useState(!!infoBiometria());
  const [temBio, setTemBio] = useState(false);
  const [totp, setTotp] = useState(!!sessao.dados.totp);
  const [novo, setNovo] = useState<string | null>(null);
  const [cod, setCod] = useState('');
  const [trocar, setTrocar] = useState(false);
  const [s0, setS0] = useState('');
  const [s1, setS1] = useState('');
  const [tempo, setTempo] = useState(Number(localStorage.getItem('trancar_min') || '3'));
  useEffect(() => { biometriaDisponivel().then(setTemBio); }, []);

  const mudarBio = async (v: boolean) => {
    if (!v) {
      if (!(await confirmar('Desligar rosto/digital'))) return;
      sessao.desligarBiometria();
      setBio(false);
      return;
    }
    try {
      const r = await registrarBiometria(sessao.dados.nome);
      if (!r) return toast('Este aparelho não permite abrir o cofre pela biometria');
      await sessao.ligarBiometria(r.cred, r.sal, r.segredo);
      setBio(true);
      toast('Ativado');
    } catch {
      toast('Cancelado');
    }
  };

  const mudarTotp = async (v: boolean) => {
    if (v) return setNovo(novoSegredo());
    if (!(await confirmar('Desligar código de 6 dígitos'))) return;
    await sessao.salvar({ totp: undefined });
    setTotp(false);
  };

  const ativarTotp = async () => {
    if (!novo || !confere(novo, cod)) return toast('Código errado. Confira no app autenticador.');
    await sessao.salvar({ totp: novo });
    setTotp(true);
    setNovo(null);
    setCod('');
    toast('Código de 6 dígitos ativado');
  };

  const salvarSenha = async () => {
    try { await abrirComSenha(s0); } catch { return toast('Senha atual errada'); }
    if (s1.length < 8) return toast('Nova senha: mínimo 8 caracteres');
    await sessao.trocarSenha(s1);
    setTrocar(false); setS0(''); setS1('');
    toast('Senha trocada');
  };

  return (
    <div className="tela sem-menu">
      <Topo titulo="Segurança" voltar={voltar} />
      <div className="cartao">
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icone n="digital" />
          <div style={{ flex: 1 }}><b>Rosto ou digital</b><div className="pequeno suave">{temBio ? 'Para abrir o app e confirmar envios' : 'Não disponível neste aparelho/navegador'}</div></div>
          {temBio && <Interruptor ligado={bio} mudar={mudarBio} />}
        </div>
      </div>
      <div className="cartao">
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icone n="relogio" />
          <div style={{ flex: 1 }}><b>Código de 6 dígitos (2 fatores)</b><div className="pequeno suave">Pedido em todo envio, troca e para ver as 12 palavras</div></div>
          <Interruptor ligado={totp} mudar={mudarTotp} />
        </div>
      </div>
      <div className="cartao">
        <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
          <Icone n="cadeado" />
          <div style={{ flex: 1 }}><b>Trancar sozinho</b><div className="pequeno suave">Depois de {tempo} min parado ou fora do app</div></div>
        </div>
        <div className="chips" style={{ marginTop: 10, marginBottom: 0 }}>
          {[1, 3, 5, 15].map((m) => <button key={m} className={'chip' + (tempo === m ? ' ativo' : '')} onClick={() => { setTempo(m); localStorage.setItem('trancar_min', String(m)); }}>{m} min</button>)}
        </div>
      </div>
      <button className="botao secundario" onClick={() => setTrocar(true)}><Icone n="chave" /> Trocar senha</button>

      <Folha aberta={!!novo} fechar={() => setNovo(null)} titulo="Ativar código de 6 dígitos">
        <ol className="passos">
          <li>Instale o <b>Google Authenticator</b> (ou Authy / Microsoft Authenticator). De preferência no <b>outro</b> aparelho (ex.: celular da esposa ou um celular velho).</li>
          <li>Toque em <b>+</b> e leia este QR Code.</li>
          <li>Digite o código que aparecer.</li>
        </ol>
        {novo && <QR texto={linkApp(novo, sessao.dados.nome)} />}
        {novo && <button className="pequeno link" style={{ display: 'block', margin: '0 auto 12px' }} onClick={() => copiar(novo, 'Chave copiada')}>Copiar chave (para digitar no app)</button>}
        <input className="valor-grande" inputMode="numeric" maxLength={6} value={cod} onChange={(e) => setCod(e.target.value.replace(/\D/g, ''))} placeholder="000000" />
        <button className="botao" disabled={cod.length !== 6} onClick={ativarTotp}>Ativar</button>
        <p className="pequeno suave">Se perder o autenticador, você entra com as 12 palavras ou o kit em outro aparelho e desliga o código.</p>
      </Folha>
      <Folha aberta={trocar} fechar={() => setTrocar(false)} titulo="Trocar senha">
        <Senha rotulo="Senha atual" valor={s0} mudar={setS0} />
        <Senha rotulo="Nova senha" valor={s1} mudar={setS1} />
        <button className="botao" onClick={salvarSenha}>Salvar</button>
      </Folha>
    </div>
  );
}

export function Recuperacao() {
  const { voltar, sessao, confirmar } = useApp();
  const [ver, setVer] = useState(false);
  const [kit, setKit] = useState(false);
  const mostrar = async () => {
    if (await confirmar('Ver as 12 palavras')) setVer(true);
  };
  if (kit)
    return (
      <div className="tela sem-menu">
        <Topo titulo="Frase da memória" voltar={() => setKit(false)} />
        <CriarKit frase={sessao.dados.frase} nome={sessao.dados.nome} pronto={() => { setKit(false); toast('Kit pronto'); }} />
      </div>
    );
  return (
    <div className="tela sem-menu">
      <Topo titulo="Recuperação" voltar={voltar} />
      <h2>As 12 palavras</h2>
      <div className="cartao">
        {ver ? (
          <div className="palavras">{sessao.dados.frase.split(' ').map((p, i) => <div className="palavra" key={i}><i>{i + 1}</i>{p}</div>)}</div>
        ) : (
          <>
            <p className="suave" style={{ marginTop: 0 }}>Elas abrem sua carteira em qualquer aparelho e em qualquer app (MetaMask, Phantom, Trust…).</p>
            <button className="botao secundario" onClick={mostrar}><Icone n="olho" /> Mostrar palavras</button>
          </>
        )}
      </div>
      <h2>Plano B: frase da memória</h2>
      <div className="cartao">
        <p className="suave" style={{ marginTop: 0 }}>Perdeu o papel? Com o <b>kit</b> + uma <b>frase que só você sabe</b> (pode falar no microfone), você recupera tudo.</p>
        <button className="botao" onClick={async () => { if (await confirmar('Criar kit de recuperação')) setKit(true); }}><Icone n="chave" /> {localStorage.getItem('kit_feito') ? 'Criar um kit novo' : 'Criar kit'}</button>
      </div>
      <h2>Plano C: sua esposa</h2>
      <div className="cartao pequeno suave">
        Cada um cria o seu kit e manda para o celular do outro. Assim, se um perder o celular <b>e</b> o papel, o kit está guardado com o outro, e só quem sabe a frase consegue abrir.
      </div>
    </div>
  );
}

export function Contatos() {
  const { voltar } = useApp();
  const [l, setL] = useState(contatos());
  return (
    <div className="tela sem-menu">
      <Topo titulo="Contatos" voltar={voltar} />
      <div className="cartao" style={{ padding: '4px 14px' }}>
        {!l.length && <p className="suave">Quando você enviar para alguém, pode salvar o endereço aqui.</p>}
        {l.map((c, i) => (
          <div className="item" key={i}>
            <Icone n={c.nome.startsWith('💳') ? 'cartao' : 'pessoas'} />
            <div className="meio"><div className="nome">{c.nome}</div><div className="sub">{REDES[c.rede as keyof typeof REDES]?.nome} · {c.endereco}</div></div>
            <button onClick={() => copiar(c.endereco)}><Icone n="copiar" t={20} /></button>
            <button onClick={() => { const n = l.filter((_, j) => j !== i); salvarContatos(n); setL(n); }}><Icone n="lixo" t={20} /></button>
          </div>
        ))}
      </div>
    </div>
  );
}

export function Instalar() {
  const { voltar } = useApp();
  const ios = /iphone|ipad/i.test(navigator.userAgent);
  return (
    <div className="tela sem-menu">
      <Topo titulo="Instalar o Vortyx" voltar={voltar} />
      <h2>{ios ? 'iPhone (Safari)' : 'Android (Chrome)'}</h2>
      <ol className="passos">
        {ios ? (
          <>
            <li>Abra o link do Vortyx no <b>Safari</b>.</li>
            <li>Toque no botão <b>Compartilhar</b> (quadrado com seta para cima).</li>
            <li>Toque em <b>Adicionar à Tela de Início</b> e depois em <b>Adicionar</b>.</li>
          </>
        ) : (
          <>
            <li>Abra o link do Vortyx no <b>Chrome</b>.</li>
            <li>Toque nos <b>3 pontinhos</b> lá em cima.</li>
            <li>Toque em <b>Instalar app</b> (ou “Adicionar à tela inicial”).</li>
          </>
        )}
        <li>Pronto: o ícone do Vortyx aparece junto dos outros apps e abre em tela cheia.</li>
      </ol>
      <h2>Computador (Windows ou Mac)</h2>
      <ol className="passos">
        <li>Abra o link no <b>Chrome</b> ou no <b>Edge</b>.</li>
        <li>Na barra de endereço, clique no ícone de <b>instalar</b> (monitor com setinha) → <b>Instalar</b>.</li>
        <li>O Vortyx vira um programa com janela própria, no menu Iniciar / Launchpad. Com Windows Hello ou Touch ID dá para entrar com rosto ou digital.</li>
      </ol>
      <div className="cartao aviso pequeno">Cada aparelho tem a sua cópia trancada. No computador, escolha <b>“Já tenho 12 palavras”</b> ou <b>“Recuperar pela frase da memória”</b> para abrir a mesma carteira.</div>
    </div>
  );
}

export function Sobre() {
  const { voltar } = useApp();
  return (
    <div className="tela sem-menu">
      <Topo titulo="Como o Vortyx protege você" voltar={voltar} />
      <div className="cartao"><b>Só você tem a chave.</b><p className="suave pequeno">O Vortyx não tem servidor guardando seu dinheiro nem suas chaves. O dinheiro fica na blockchain (Bitcoin, Ethereum, Solana…) e a chave fica só no seu aparelho.</p></div>
      <div className="cartao"><b>Tranca forte.</b><p className="suave pequeno">A chave é guardada com AES-256 (padrão militar) e a senha passa por scrypt, que deixa a tentativa de adivinhar a senha milhões de vezes mais lenta. Com rosto/digital, o segredo sai do chip de segurança do aparelho (passkey).</p></div>
      <div className="cartao"><b>Confirmação em tudo que mexe no dinheiro.</b><p className="suave pequeno">Enviar, trocar e ver as palavras pede rosto/digital ou o código de 6 dígitos.</p></div>
      <div className="cartao"><b>3 jeitos de recuperar.</b><p className="suave pequeno">12 palavras no papel · kit + frase da memória · kit guardado com a esposa.</p></div>
      <div className="cartao aviso"><b>O que ninguém pode fazer por você:</b><p className="pequeno" style={{ marginBottom: 0 }}>Se perder as 12 palavras <b>e</b> o kit, ninguém recupera, nem quem fez o app. Envio na blockchain não tem estorno. Nunca digite suas palavras em site nenhum.</p></div>
    </div>
  );
}

export function Apagar() {
  const { voltar, confirmar } = useApp();
  const [txt, setTxt] = useState('');
  return (
    <div className="tela sem-menu">
      <Topo titulo="Apagar deste aparelho" voltar={voltar} />
      <div className="cartao perigo">Isso apaga a carteira <b>só deste aparelho</b>. O dinheiro continua na blockchain e volta com as 12 palavras ou o kit. Sem eles, perde tudo.</div>
      <div className="campo"><label>Digite APAGAR para confirmar</label><input className="entrada" value={txt} onChange={(e) => setTxt(e.target.value)} /></div>
      <button className="botao perigo" disabled={txt.trim().toUpperCase() !== 'APAGAR'} onClick={async () => {
        if (!(await confirmar('Apagar carteira deste aparelho'))) return;
        apagarCofre();
        localStorage.removeItem('kit_feito');
        location.reload();
      }}>Apagar</button>
    </div>
  );
}
