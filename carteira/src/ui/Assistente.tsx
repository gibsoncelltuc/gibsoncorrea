import { useEffect, useRef, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, Interruptor, toast, vozDisponivel } from './comuns';
import { historico, salvarHistorico, responder, falar, calar, chaveClaude, salvarChave, type Msg } from '../core/assistente';

type Rec = { lang: string; interimResults: boolean; continuous: boolean; start: () => void; stop: () => void; onresult: (e: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void; onend: () => void; onerror: (e: { error?: string }) => void };

const SUGESTOES = ['Quais as melhores memecoins agora?', 'Preço do bitcoin', 'Como está meu robô?', 'O que é stop loss?', 'Qual o melhor cartão cripto?', 'Resultado dos testes'];

export function Assistente() {
  const { voltar } = useApp();
  const [msgs, setMsgs] = useState<Msg[]>(historico);
  const [texto, setTexto] = useState('');
  const [pensando, setPensando] = useState(false);
  const [ouvindo, setOuvindo] = useState(false);
  const [falando, setFalando] = useState(false);
  const [vozLigada, setVozLigada] = useState(localStorage.getItem('assistente_voz') !== '0');
  const [conversa, setConversa] = useState(false);
  const [ajustes, setAjustes] = useState(false);
  const [chave, setChave] = useState(chaveClaude());
  const rec = useRef<Rec | null>(null);
  const conversaRef = useRef(false);
  const fim = useRef<HTMLDivElement>(null);
  conversaRef.current = conversa;

  useEffect(() => { fim.current?.scrollIntoView({ behavior: 'smooth' }); salvarHistorico(msgs); }, [msgs, pensando]);
  useEffect(() => () => { calar(); rec.current?.stop(); }, []);

  const ouvir = () => {
    if (!vozDisponivel()) { toast('Este navegador não tem reconhecimento de voz. Use o Chrome ou digite.'); return; }
    if (ouvindo) { rec.current?.stop(); return; }
    calar(); setFalando(false);
    const w = window as unknown as { SpeechRecognition?: new () => Rec; webkitSpeechRecognition?: new () => Rec };
    const r = new (w.SpeechRecognition || w.webkitSpeechRecognition)!();
    r.lang = 'pt-BR'; r.interimResults = false; r.continuous = false;
    let ouviuAlgo = false;
    r.onresult = (e) => { ouviuAlgo = true; enviar(Array.from(e.results).map((x) => x[0].transcript).join(' ')); };
    r.onend = () => { setOuvindo(false); if (!ouviuAlgo && conversaRef.current) setConversa(false); };
    r.onerror = (e) => { setOuvindo(false); if (e.error !== 'no-speech' && e.error !== 'aborted') toast('Não consegui ouvir. Confira a permissão do microfone.'); };
    rec.current = r; setOuvindo(true); r.start();
  };

  const enviar = async (q: string) => {
    q = q.trim();
    if (!q || pensando) return;
    setTexto('');
    const novo: Msg[] = [...msgs, { quem: 'eu', texto: q, t: Date.now() }];
    setMsgs(novo); setPensando(true);
    const r = await responder(novo);
    setPensando(false);
    setMsgs((m) => [...m, r]);
    if (vozLigada) {
      setFalando(true);
      falar(r.texto, () => { setFalando(false); if (conversaRef.current) setTimeout(ouvir, 300); });
    } else if (conversaRef.current) setTimeout(ouvir, 300);
  };

  const iniciarConversa = () => { setConversa(true); conversaRef.current = true; ouvir(); };
  const pararConversa = () => { setConversa(false); conversaRef.current = false; rec.current?.stop(); calar(); setFalando(false); };

  const estado = ouvindo ? 'Ouvindo… pode falar' : pensando ? 'Pensando…' : falando ? 'Falando… toque para interromper' : conversa ? 'Conversa ligada' : 'Toque e fale';

  return (
    <div className="tela sem-menu" style={{ display: 'flex', flexDirection: 'column', minHeight: '100dvh' }}>
      <Topo titulo="Assistente" voltar={() => { pararConversa(); voltar(); }} direita={<button className="voltar" onClick={() => setAjustes(true)} aria-label="Ajustes"><Icone n="engrenagem" /></button>} />
      <div className="suave" style={{ fontSize: 13, marginBottom: 8 }}>
        {chave ? 'Modo Claude: conversa livre + dados ao vivo.' : 'Modo local (grátis): preços, memecoins, robô e dúvidas. Toque na engrenagem para ativar conversa livre.'}
      </div>

      <div style={{ flex: 1, overflowY: 'auto', paddingBottom: 12 }}>
        {!msgs.length && (
          <div className="cartao pequeno">
            <div style={{ fontWeight: 700, marginBottom: 6 }}>Pergunte por voz ou texto</div>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: 6 }}>
              {SUGESTOES.map((s) => <button key={s} className="chip" onClick={() => enviar(s)}>{s}</button>)}
            </div>
          </div>
        )}
        {msgs.map((m, i) => (
          <div key={i} style={{ display: 'flex', justifyContent: m.quem === 'eu' ? 'flex-end' : 'flex-start', margin: '6px 0' }}>
            <div style={{ maxWidth: '85%', padding: '10px 12px', borderRadius: 14, background: m.quem === 'eu' ? 'var(--acento-fundo)' : 'var(--cartao2)', color: m.quem === 'eu' ? '#fff' : undefined, border: m.quem === 'eu' ? 'none' : '1px solid var(--linha)', whiteSpace: 'pre-wrap', lineHeight: 1.4 }}>
              {m.texto}
              {m.quem === 'ia' && (
                <div style={{ display: 'flex', gap: 10, marginTop: 6, fontSize: 12 }} className="suave">
                  <span>{m.fonte === 'claude' ? 'Claude' : 'local'}</span>
                  <button style={{ fontSize: 12, color: "var(--acento-texto)", fontWeight: 600 }} onClick={() => { setFalando(true); falar(m.texto, () => setFalando(false)); }}>ouvir</button>
                </div>
              )}
            </div>
          </div>
        ))}
        {pensando && <div className="suave" style={{ margin: '6px 0' }}>Pensando…</div>}
        <div ref={fim} />
      </div>

      <div style={{ textAlign: 'center', margin: '6px 0' }}>
        <button
          className={'mic' + (ouvindo ? ' ouvindo' : '')}
          style={{ width: 78, height: 78, borderRadius: 39, margin: '0 auto', background: ouvindo ? undefined : 'var(--acento-fundo)', borderColor: 'transparent', color: '#fff' }}
          onClick={() => (falando ? (calar(), setFalando(false)) : ouvir())}
          aria-label="Falar com a assistente"
        >
          <Icone n="mic" t={34} />
        </button>
        <div className="suave" style={{ fontSize: 13, marginTop: 6 }}>{estado}</div>
        <button style={{ fontSize: 14, marginTop: 4, color: "var(--acento-texto)", fontWeight: 600 }} onClick={conversa ? pararConversa : iniciarConversa}>
          {conversa ? 'Parar conversa contínua' : 'Conversa contínua (mãos livres)'}
        </button>
      </div>

      <form style={{ display: 'flex', gap: 8, paddingBottom: 'max(10px, env(safe-area-inset-bottom))' }} onSubmit={(e) => { e.preventDefault(); enviar(texto); }}>
        <input className="entrada" style={{ flex: 1, margin: 0 }} placeholder="Ou digite sua pergunta" value={texto} onChange={(e) => setTexto(e.target.value)} />
        <button className="botao" style={{ width: 'auto', margin: 0, padding: '0 16px' }} disabled={!texto.trim() || pensando}>Enviar</button>
      </form>

      <Folha aberta={ajustes} fechar={() => setAjustes(false)} titulo="Ajustes da assistente">
        <div className="linha-info" style={{ alignItems: 'center' }}>
          <span>Responder em voz alta</span>
          <Interruptor ligado={vozLigada} mudar={(v) => { setVozLigada(v); localStorage.setItem('assistente_voz', v ? '1' : '0'); if (!v) calar(); }} />
        </div>
        <h3 style={{ marginTop: 16 }}>Modo Claude (opcional)</h3>
        <p className="suave" style={{ fontSize: 14 }}>
          Com uma chave da Anthropic a assistente conversa sobre qualquer assunto e usa os dados ao vivo do app. A chave fica guardada só neste aparelho e as perguntas vão direto para a Anthropic. Crie em console.anthropic.com (API Keys). Custa por uso, em geral centavos por conversa.
        </p>
        <div className="campo">
          <label>Chave da API</label>
          <input className="entrada" type="password" placeholder="sk-ant-…" value={chave} onChange={(e) => setChave(e.target.value)} autoComplete="off" />
        </div>
        <button className="botao" onClick={() => { salvarChave(chave); toast(chave ? 'Modo Claude ativado' : 'Modo local'); setAjustes(false); }}>Salvar</button>
        {chaveClaude() && <button className="botao secundario" onClick={() => { salvarChave(''); setChave(''); toast('Chave removida'); }}>Remover chave</button>}
        <button className="botao secundario" onClick={() => { setMsgs([]); toast('Conversa apagada'); }}>Apagar conversa</button>
      </Folha>
    </div>
  );
}
