// Kit de recuperação: as 12 palavras trancadas com uma frase que só você sabe
import { useState } from 'react';
import { criarKit, forcaMemoria, kitParaTexto, type Kit } from '../core/cofre';
import { Icone, Microfone, copiar, toast } from './comuns';

export function CriarKit({ frase, nome, pronto, pular }: { frase: string; nome: string; pronto: () => void; pular?: () => void }) {
  const [mem, setMem] = useState('');
  const [mem2, setMem2] = useState('');
  const [dica, setDica] = useState('');
  const [kit, setKit] = useState<Kit | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const f = forcaMemoria(mem);

  const gerar = async () => {
    if (!f.ok) return toast(f.aviso);
    if (forcaMemoria(mem2).ok === false || normal(mem) !== normal(mem2)) return toast('A confirmação não bate com a frase');
    setOcupado(true);
    try {
      setKit(await criarKit(frase, mem, dica.trim()));
      localStorage.setItem('kit_feito', '1');
    } finally {
      setOcupado(false);
    }
  };

  if (kit) return <GuardarKit kit={kit} nome={nome} pronto={pronto} />;

  return (
    <>
      <p className="suave">Se um dia você perder o papel das 12 palavras, dá para recuperar com uma <b>frase que está na sua cabeça</b>. Exemplo: <i>“Maria José da Silva, Rua das Palmeiras, Caruaru”</i>.</p>
      <div className="cartao aviso pequeno">
        <b>Como funciona:</b> o app tranca as 12 palavras com essa frase e gera um <b>kit</b> (um arquivo). Guarde o kit no seu e-mail, no WhatsApp e no celular da sua esposa. Para abrir, precisa do kit <b>E</b> da frase. Só o kit não abre nada; só a frase também não.
      </div>
      <div className="campo">
        <label>Sua frase da memória (pode falar no microfone)</label>
        <div className="com-botao">
          <textarea className="entrada" rows={2} value={mem} onChange={(e) => setMem(e.target.value)} />
          <Microfone ouviu={setMem} />
        </div>
        <div className="medidor"><div style={{ width: `${Math.min(100, (mem.length / 40) * 100)}%`, background: f.ok ? 'var(--verde)' : 'var(--ouro)' }} /></div>
        <p className="pequeno" style={{ color: f.ok ? 'var(--verde)' : 'var(--suave)' }}>{mem ? f.aviso : 'Nome sozinho é fácil de adivinhar. Junte nome completo + lugar + algo só seu.'}</p>
      </div>
      <div className="campo">
        <label>Repita a frase</label>
        <div className="com-botao">
          <textarea className="entrada" rows={2} value={mem2} onChange={(e) => setMem2(e.target.value)} />
          <Microfone ouviu={setMem2} />
        </div>
      </div>
      <div className="campo">
        <label>Dica para lembrar (opcional, fica visível no kit)</label>
        <input className="entrada" value={dica} onChange={(e) => setDica(e.target.value)} placeholder="Ex.: vó + rua + cidade" />
      </div>
      <button className="botao" disabled={ocupado} onClick={gerar}>{ocupado ? <><span className="carregando" /> Trancando (leva alguns segundos)…</> : 'Criar kit de recuperação'}</button>
      {pular && <button className="botao secundario" onClick={pular}>Fazer depois</button>}
    </>
  );
}

const normal = (t: string) => t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]/g, '');

function GuardarKit({ kit, nome, pronto }: { kit: Kit; nome: string; pronto: () => void }) {
  const texto = kitParaTexto(kit);
  const arquivo = () => new File([JSON.stringify(kit, null, 1)], `cofre-kit-${(nome || 'carteira').toLowerCase().replace(/\W+/g, '-')}.json`, { type: 'application/json' });
  const compartilhar = async () => {
    const f = arquivo();
    try {
      if (navigator.canShare?.({ files: [f] })) await navigator.share({ files: [f], title: 'Kit de recuperação do Vortyx' });
      else await navigator.share({ title: 'Kit de recuperação do Vortyx', text: texto });
    } catch {
      /* cancelado */
    }
  };
  const baixar = () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(arquivo());
    a.download = arquivo().name;
    a.click();
    toast('Kit baixado');
  };
  return (
    <>
      <div className="cartao ok"><Icone n="check" cor="var(--verde)" /> Kit criado. Agora guarde ele em <b>pelo menos 2 lugares</b>.</div>
      <ol className="passos">
        <li>Mande para o seu próprio e-mail ou para o seu WhatsApp (“conversa comigo mesmo”).</li>
        <li>Mande para o celular da sua esposa (e ela manda o dela para você).</li>
        <li>Se quiser, salve no Google Drive ou no iCloud.</li>
      </ol>
      {'share' in navigator && <button className="botao" onClick={compartilhar}><Icone n="compartilhar" /> Enviar o kit</button>}
      <button className="botao secundario" onClick={baixar}><Icone n="baixar" /> Baixar arquivo</button>
      <button className="botao secundario" onClick={() => copiar(texto, 'Código do kit copiado')}><Icone n="copiar" /> Copiar código</button>
      <button className="botao ouro" style={{ marginTop: 20 }} onClick={pronto}>Já guardei</button>
    </>
  );
}
