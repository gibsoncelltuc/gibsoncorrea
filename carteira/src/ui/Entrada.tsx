// Primeiro acesso, desbloqueio e recuperação
import { useEffect, useMemo, useState } from 'react';
import { novaFrase, fraseValida, normalizarFrase, PALAVRAS } from '../core/keys';
import {
  criarCofre, abrirComSenha, abrirComBiometria, infoBiometria, apagarCofre, abrirKit, textoParaKit, type Sessao, type Kit,
} from '../core/cofre';
import { biometriaDisponivel, registrarBiometria, lerSegredo } from '../core/bio';
import { Icone, Senha, Topo, toast, Microfone, Carregando } from './comuns';
import { CriarKit } from './Kit';

type Passo = 'inicio' | 'senha' | 'palavras' | 'conferir' | 'kit' | 'bio' | 'importar' | 'recuperar';

export function Boas({ pronto }: { pronto: (s: Sessao) => void }) {
  const [passo, setPasso] = useState<Passo>('inicio');
  const [origem, setOrigem] = useState<'nova' | 'importar' | 'kit'>('nova');
  const [frase, setFrase] = useState('');
  const [nome, setNome] = useState('');
  const [s1, setS1] = useState('');
  const [s2, setS2] = useState('');
  const [sessao, setSessao] = useState<Sessao | null>(null);
  const [ocupado, setOcupado] = useState(false);

  const criar = async () => {
    if (s1.length < 8) return toast('A senha precisa ter pelo menos 8 caracteres');
    if (s1 !== s2) return toast('As senhas não são iguais');
    setOcupado(true);
    try {
      const f = origem === 'nova' ? novaFrase() : frase;
      setFrase(f);
      const s = await criarCofre(s1, { frase: f, nome: nome.trim() });
      setSessao(s);
      setS1('');
      setS2('');
      setPasso(origem === 'nova' ? 'palavras' : origem === 'importar' ? 'kit' : 'bio');
    } finally {
      setOcupado(false);
    }
  };

  if (passo === 'inicio')
    return (
      <div className="tela sem-menu">
        <div className="marca">
          <img src="./icone-192.png" alt="" />
          <h1>Vortyx</h1>
          <p className="suave">Seu dinheiro em cripto. Só você tem a chave.</p>
        </div>
        <div className="cartao">
          <div className="item" style={{ border: 0 }}><Icone n="escudo" cor="var(--acento-texto)" /><div className="meio">As chaves ficam só neste aparelho, trancadas com criptografia.</div></div>
          <div className="item" style={{ border: 0 }}><Icone n="digital" cor="var(--acento-texto)" /><div className="meio">Entra com rosto ou digital.</div></div>
          <div className="item" style={{ border: 0 }}><Icone n="chave" cor="var(--acento-texto)" /><div className="meio">12 palavras + frase da memória para recuperar.</div></div>
        </div>
        <button className="botao" style={{ marginTop: 18 }} onClick={() => { setOrigem('nova'); setPasso('senha'); }}>Criar minha carteira</button>
        <button className="botao secundario" onClick={() => { setOrigem('importar'); setPasso('importar'); }}>Já tenho 12 palavras</button>
        <button className="botao secundario" onClick={() => { setOrigem('kit'); setPasso('recuperar'); }}>Recuperar pela frase da memória</button>
      </div>
    );

  if (passo === 'senha')
    return (
      <div className="tela sem-menu">
        <Topo titulo="Crie sua senha" voltar={() => setPasso(origem === 'nova' ? 'inicio' : origem === 'importar' ? 'importar' : 'recuperar')} />
        <p className="suave">Essa senha tranca a carteira neste aparelho. Depois você vai poder entrar com o rosto ou a digital.</p>
        <div className="campo">
          <label>Seu nome (opcional)</label>
          <input className="entrada" value={nome} onChange={(e) => setNome(e.target.value)} placeholder="Ex.: Gibson" />
        </div>
        <Senha rotulo="Senha (mínimo 8 caracteres)" valor={s1} mudar={setS1} />
        <Senha rotulo="Repita a senha" valor={s2} mudar={setS2} />
        <button className="botao" disabled={ocupado} onClick={criar}>{ocupado ? <><span className="carregando" /> Trancando o cofre…</> : 'Continuar'}</button>
      </div>
    );

  if (passo === 'palavras') return <MostrarPalavras frase={frase} seguir={() => setPasso('conferir')} />;
  if (passo === 'conferir') return <Conferir frase={frase} voltar={() => setPasso('palavras')} seguir={() => setPasso('kit')} />;

  if (passo === 'kit' && sessao)
    return (
      <div className="tela sem-menu">
        <Topo titulo="Plano B: frase da memória" />
        <CriarKit frase={sessao.dados.frase} nome={sessao.dados.nome} pronto={() => setPasso('bio')} pular={() => setPasso('bio')} />
      </div>
    );

  if (passo === 'bio' && sessao) return <AtivarBio sessao={sessao} pronto={() => pronto(sessao)} />;

  if (passo === 'importar')
    return (
      <div className="tela sem-menu">
        <Topo titulo="Entrar com 12 palavras" voltar={() => setPasso('inicio')} />
        <p className="suave">Digite ou cole as 12 palavras (serve a de MetaMask, Phantom, Trust Wallet…).</p>
        <textarea className="entrada" rows={4} value={frase} onChange={(e) => setFrase(e.target.value)} placeholder="palavra1 palavra2 palavra3 …" autoCapitalize="none" autoCorrect="off" spellCheck={false} />
        <p className="pequeno suave">{normalizarFrase(frase).split(' ').filter(Boolean).length} de 12 palavras</p>
        <button className="botao" onClick={() => {
          if (!fraseValida(frase)) return toast('Essas palavras não formam uma frase válida. Confira a ordem e a grafia.');
          setFrase(normalizarFrase(frase));
          setPasso('senha');
        }}>Continuar</button>
      </div>
    );

  if (passo === 'recuperar')
    return <RecuperarKit voltar={() => setPasso('inicio')} achou={(f) => { setFrase(f); setPasso('senha'); }} />;

  return null;
}

function MostrarPalavras({ frase, seguir }: { frase: string; seguir: () => void }) {
  const [ver, setVer] = useState(false);
  return (
    <div className="tela sem-menu">
      <Topo titulo="Suas 12 palavras" />
      <div className="cartao aviso">
        <b>Escreva no papel, na ordem.</b> Quem tiver essas palavras tem o seu dinheiro. Não tire print, não mande para ninguém, nenhum suporte vai pedir.
      </div>
      <div className={'palavras' + (ver ? '' : ' borrado')} style={{ margin: '16px 0' }}>
        {frase.split(' ').map((p, i) => (
          <div className="palavra" key={i}><i>{i + 1}</i>{p}</div>
        ))}
      </div>
      {!ver ? (
        <button className="botao secundario" onClick={() => setVer(true)}><Icone n="olho" /> Mostrar palavras</button>
      ) : (
        <button className="botao" onClick={seguir}>Já anotei no papel</button>
      )}
    </div>
  );
}

function Conferir({ frase, voltar, seguir }: { frase: string; voltar: () => void; seguir: () => void }) {
  const palavras = frase.split(' ');
  const perguntas = useMemo(() => {
    const pos = new Set<number>();
    while (pos.size < 3) pos.add(Math.floor(Math.random() * 12));
    return [...pos].sort((a, b) => a - b).map((p) => {
      const ops = new Set([palavras[p]]);
      while (ops.size < 3) ops.add(PALAVRAS[Math.floor(Math.random() * PALAVRAS.length)]);
      return { p, ops: [...ops].sort(() => Math.random() - 0.5) };
    });
  }, [frase]);
  const [resp, setResp] = useState<Record<number, string>>({});
  const tudoCerto = perguntas.every((q) => resp[q.p] === palavras[q.p]);
  return (
    <div className="tela sem-menu">
      <Topo titulo="Confira" voltar={voltar} />
      <p className="suave">Toque na palavra certa de cada número, olhando o seu papel.</p>
      {perguntas.map((q) => (
        <div className="cartao" key={q.p}>
          <div style={{ marginBottom: 10, fontWeight: 650 }}>Palavra nº {q.p + 1}</div>
          <div className="chips" style={{ margin: 0 }}>
            {q.ops.map((o) => (
              <button key={o} className={'chip' + (resp[q.p] === o ? ' ativo' : '')} onClick={() => setResp({ ...resp, [q.p]: o })}>{o}</button>
            ))}
          </div>
        </div>
      ))}
      <button className="botao" disabled={!tudoCerto} onClick={seguir}>Confirmar</button>
      {Object.keys(resp).length === 3 && !tudoCerto && <p className="vermelho centro">Alguma está errada. Confira o papel.</p>}
    </div>
  );
}

function AtivarBio({ sessao, pronto }: { sessao: Sessao; pronto: () => void }) {
  const [tem, setTem] = useState<boolean | null>(null);
  const [ocupado, setOcupado] = useState(false);
  useEffect(() => { biometriaDisponivel().then(setTem); }, []);
  const ativar = async () => {
    setOcupado(true);
    try {
      const r = await registrarBiometria(sessao.dados.nome);
      if (!r) {
        toast('Este aparelho não permite abrir o cofre pela biometria. Use a senha.');
        return pronto();
      }
      await sessao.ligarBiometria(r.cred, r.sal, r.segredo);
      toast('Rosto/digital ativado!');
      pronto();
    } catch {
      toast('Biometria cancelada');
    } finally {
      setOcupado(false);
    }
  };
  return (
    <div className="tela sem-menu">
      <Topo titulo="Entrar com rosto ou digital" />
      <div className="centro" style={{ margin: '30px 0' }}>
        <div style={{ width: 110, height: 110, borderRadius: 36, background: 'var(--acento-tinta)', display: 'inline-grid', placeItems: 'center' }}>
          <Icone n="digital" t={60} cor="var(--acento-texto)" />
        </div>
      </div>
      {tem === null ? <Carregando /> : tem ? (
        <>
          <p className="suave centro">Abra o Vortyx só olhando para o celular ou encostando o dedo. A senha continua valendo como reserva.</p>
          <button className="botao" disabled={ocupado} onClick={ativar}>{ocupado ? <span className="carregando" /> : 'Ativar'}</button>
          <button className="botao secundario" onClick={pronto}>Agora não</button>
        </>
      ) : (
        <>
          <p className="suave centro">Este aparelho ou navegador não tem leitor de rosto/digital disponível. Você vai entrar com a senha.</p>
          <button className="botao" onClick={pronto}>Continuar</button>
        </>
      )}
    </div>
  );
}

export function RecuperarKit({ voltar, achou }: { voltar: () => void; achou: (frase: string) => void }) {
  const [kit, setKit] = useState<Kit | null>(null);
  const [texto, setTexto] = useState('');
  const [mem, setMem] = useState('');
  const [ocupado, setOcupado] = useState(false);
  const lerArquivo = (f?: File) => {
    if (!f) return;
    f.text().then((t) => {
      try { setKit(textoParaKit(t)); } catch { toast('Esse arquivo não é um kit do Vortyx'); }
    });
  };
  const abrir = async () => {
    if (!kit) return;
    setOcupado(true);
    try {
      achou(await abrirKit(kit, mem));
    } catch (e) {
      toast((e as Error).message);
    } finally {
      setOcupado(false);
    }
  };
  return (
    <div className="tela sem-menu">
      <Topo titulo="Recuperar" voltar={voltar} />
      {!kit ? (
        <>
          <p className="suave">Abra o <b>kit de recuperação</b> que você guardou (no e-mail, WhatsApp, Drive ou no celular da sua esposa).</p>
          <label className="botao secundario"><Icone n="baixar" /> Escolher arquivo do kit<input type="file" accept=".json,.txt,application/json,text/plain" hidden onChange={(e) => lerArquivo(e.target.files?.[0])} /></label>
          <p className="centro suave pequeno">ou cole o código que começa com COFRE1:</p>
          <textarea className="entrada" rows={3} value={texto} onChange={(e) => setTexto(e.target.value)} placeholder="COFRE1:…" />
          <button className="botao" style={{ marginTop: 10 }} disabled={!texto.trim()} onClick={() => { try { setKit(textoParaKit(texto)); } catch { toast('Código inválido'); } }}>Continuar</button>
        </>
      ) : (
        <>
          <div className="cartao ok">Kit encontrado.{kit.dica && <> Dica: <b>{kit.dica}</b></>}</div>
          <div className="campo">
            <label>Fale ou digite a sua frase da memória</label>
            <div className="com-botao">
              <textarea className="entrada" rows={2} value={mem} onChange={(e) => setMem(e.target.value)} />
              <Microfone ouviu={(t) => setMem(t)} />
            </div>
            <p className="pequeno suave">Acento, maiúscula e pontuação não importam.</p>
          </div>
          <button className="botao" disabled={ocupado || !mem.trim()} onClick={abrir}>{ocupado ? <><span className="carregando" /> Abrindo o kit…</> : 'Recuperar'}</button>
        </>
      )}
    </div>
  );
}

export function Desbloquear({ pronto, recomecar }: { pronto: (s: Sessao) => void; recomecar: () => void }) {
  const [senha, setSenha] = useState('');
  const [ocupado, setOcupado] = useState(false);
  const [esqueci, setEsqueci] = useState(false);
  const bio = infoBiometria();

  const porBio = async () => {
    if (!bio) return;
    try {
      const s = await lerSegredo(bio.cred, bio.sal);
      if (!s) return toast('Não foi possível ler a biometria');
      pronto(await abrirComBiometria(s));
    } catch {
      toast('Biometria cancelada. Use a senha.');
    }
  };
  useEffect(() => { if (bio) porBio(); }, []);

  const porSenha = async () => {
    setOcupado(true);
    try {
      pronto(await abrirComSenha(senha));
    } catch (e) {
      toast((e as Error).message);
      setSenha('');
    } finally {
      setOcupado(false);
    }
  };

  if (esqueci)
    return (
      <div className="tela sem-menu">
        <Topo titulo="Esqueci a senha" voltar={() => setEsqueci(false)} />
        <p>Sem a senha, o jeito é refazer a carteira neste aparelho usando as <b>12 palavras</b> ou o <b>kit + frase da memória</b>. O dinheiro não some: ele está na blockchain, e as palavras abrem tudo de novo.</p>
        <div className="cartao perigo">Só faça isso se você tiver as 12 palavras ou o kit. Sem eles não existe recuperação.</div>
        <button className="botao perigo" onClick={() => { if (confirm('Apagar a carteira deste aparelho e recuperar?')) { apagarCofre(); recomecar(); } }}>Tenho as palavras/kit, recuperar</button>
      </div>
    );

  return (
    <div className="tela sem-menu">
      <div className="marca">
        <img src="./icone-192.png" alt="" />
        <h1>Vortyx</h1>
      </div>
      {bio && (
        <button className="botao" onClick={porBio} style={{ marginBottom: 18 }}><Icone n="digital" /> Entrar com rosto ou digital</button>
      )}
      <form onSubmit={(e) => { e.preventDefault(); porSenha(); }}>
        <Senha rotulo="Senha" valor={senha} mudar={setSenha} auto={!bio} />
        <button className={'botao' + (bio ? ' secundario' : '')} disabled={ocupado || !senha}>{ocupado ? <span className="carregando" /> : 'Entrar com senha'}</button>
      </form>
      <button className="botao secundario" style={{ background: 'none', color: 'var(--suave)' }} onClick={() => setEsqueci(true)}>Esqueci a senha</button>
    </div>
  );
}
