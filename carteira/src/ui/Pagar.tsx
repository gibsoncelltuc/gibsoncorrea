// Pagar QR Code Pix de qualquer lugar e cobrar com QR Code
import { useEffect, useRef, useState } from 'react';
import jsQR from 'jsqr';
import { useApp } from './contexto';
import { Icone, Topo, QR, copiar, toast, Folha } from './comuns';
import { lerPix, gerarPix, categoria, type CobrancaPix } from '../core/pix';
import { salvarGasto, anotarPreco } from '../core/financas';
import { brl, usd } from '../core/mercado';
import { MOEDAS } from '../core/redes';

export interface Parceiro { id: string; nome: string; link: string; nota: string }
export const PARCEIROS: Parceiro[] = [
  { id: 'bitget', nome: 'Bitget Wallet', link: 'https://web3.bitget.com/', nota: 'Paga Pix com USDT/USDC direto da carteira' },
  { id: 'oobit', nome: 'Oobit', link: 'https://www.oobit.com/', nota: 'Paga Pix com USDT' },
  { id: 'binance', nome: 'Binance', link: 'https://app.binance.com/', nota: 'Paga com o saldo da corretora' },
  { id: 'redotpay', nome: 'RedotPay', link: 'https://www.redotpay.com/', nota: 'Cartão e envio para conta no Brasil' },
];
export const parceiro = (): Parceiro => PARCEIROS.find((p) => p.id === localStorage.getItem('parceiro')) || PARCEIROS[0];

export function Pagar() {
  const { dolar } = useApp();
  const v = useRef<HTMLVideoElement>(null);
  const [cob, setCob] = useState<CobrancaPix | null>(null);
  const [erro, setErro] = useState('');
  const [colar, setColar] = useState(false);
  const [txt, setTxt] = useState('');

  useEffect(() => {
    if (cob) return;
    let stream: MediaStream | null = null;
    let parar = false;
    const cv = document.createElement('canvas');
    const ctx = cv.getContext('2d', { willReadFrequently: true })!;
    (async () => {
      try {
        stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment', width: { ideal: 1280 } } });
        if (!v.current) return;
        v.current.srcObject = stream;
        await v.current.play();
        const ler = () => {
          if (parar || !v.current) return;
          const w = v.current.videoWidth, h = v.current.videoHeight;
          if (w && h) {
            cv.width = w; cv.height = h;
            ctx.drawImage(v.current, 0, 0, w, h);
            const r = jsQR(ctx.getImageData(0, 0, w, h).data, w, h, { inversionAttempts: 'dontInvert' });
            if (r?.data) {
              try { setCob(lerPix(r.data)); navigator.vibrate?.(60); return; } catch (e) { setErro((e as Error).message); }
            }
          }
          setTimeout(() => requestAnimationFrame(ler), 120);
        };
        ler();
      } catch {
        setErro('Libere a câmera para ler o QR Code (ou cole o código Pix).');
      }
    })();
    return () => { parar = true; stream?.getTracks().forEach((t) => t.stop()); };
  }, [cob]);

  if (cob) return <ConfirmarPix cob={cob} dolar={dolar} voltar={() => setCob(null)} />;

  return (
    <div className="tela">
      <Topo titulo="Pagar" />
      <div className="camera" style={{ aspectRatio: '3/4' }}>
        <video ref={v} playsInline muted />
        <div className="mira" />
      </div>
      <p className="centro suave">Aponte para o QR Code Pix do caixa, do posto, da farmácia…</p>
      {erro && <div className="cartao aviso pequeno">{erro}</div>}
      <button className="botao secundario" onClick={() => setColar(true)}><Icone n="copiar" /> Colar código Pix (copia e cola)</button>
      <Folha aberta={colar} fechar={() => setColar(false)} titulo="Pix copia e cola">
        <textarea className="entrada" rows={4} value={txt} onChange={(e) => setTxt(e.target.value)} placeholder="00020126…" />
        <button className="botao" style={{ marginTop: 10 }} onClick={() => { try { setCob(lerPix(txt)); setColar(false); } catch (e) { toast((e as Error).message); } }}>Continuar</button>
      </Folha>
    </div>
  );
}

function ConfirmarPix({ cob, dolar, voltar }: { cob: CobrancaPix; dolar: number; voltar: () => void }) {
  const { posicoes, abrir, irAba } = useApp();
  const [valor, setValor] = useState(cob.valor ? cob.valor.toFixed(2).replace('.', ',') : '');
  const [moeda, setMoeda] = useState<'USDT' | 'USDC'>((localStorage.getItem('moeda_pag') as 'USDT' | 'USDC') || 'USDT');
  const [etapa, setEtapa] = useState<'conferir' | 'pagar' | 'feito'>('conferir');
  const [litros, setLitros] = useState('');
  const p = parceiro();
  const brlNum = Number(valor.replace(/\./g, '').replace(',', '.')) || 0;
  const usdNum = brlNum / dolar;
  const cat = categoria(cob.mcc, cob.nome);
  const saldoStable = (posicoes || []).filter((x) => x.moeda.simbolo === moeda).reduce((s, x) => s + x.qtd, 0);

  const registrar = () => {
    const l = Number(litros.replace(',', '.')) || undefined;
    salvarGasto({ id: cob.txid || String(Date.now()), t: Date.now(), valorBRL: brlNum, valorUSD: usdNum, moeda, loja: cob.nome, cidade: cob.cidade, categoria: cat, via: p.nome, litros: l });
    if (cat === 'Combustível' && l) anotarPreco(cob.nome.toUpperCase(), brlNum / l);
    setEtapa('feito');
  };

  if (etapa === 'feito')
    return (
      <div className="tela sem-menu centro">
        <div style={{ margin: '60px auto 20px', width: 100, height: 100, borderRadius: 50, background: 'var(--verde-escuro)', display: 'grid', placeItems: 'center' }}><Icone n="check" t={56} cor="var(--verde)" g={3} /></div>
        <h1>Pagamento anotado</h1>
        <p className="suave">{brl(brlNum)} em {cob.nome} · {cat}</p>
        <button className="botao" onClick={voltar}>Pagar outro</button>
        <button className="botao secundario" onClick={() => irAba('financas')}>Ver minhas finanças</button>
      </div>
    );

  return (
    <div className="tela sem-menu">
      <Topo titulo="Pagar Pix" voltar={voltar} />
      {!cob.crcOk && <div className="cartao perigo"><b>QR Code com defeito ou adulterado.</b> Não pague, peça outro no caixa.</div>}
      <div className="cartao centro">
        <div className="suave pequeno">Pagando para</div>
        <div style={{ fontSize: 22, fontWeight: 800, margin: '4px 0' }}>{cob.nome}</div>
        <div className="suave pequeno">{cob.cidade} · {cat}</div>
        {cob.chave && <div className="suave pequeno" style={{ marginTop: 6 }}>Chave: {cob.chave}</div>}
      </div>
      <div className="cartao">
        <div className="pequeno suave centro">Valor em reais</div>
        <input className="valor-grande" inputMode="decimal" value={valor} onChange={(e) => setValor(e.target.value)} placeholder="R$ 0,00" readOnly={!!cob.valor} />
        {cob.dinamico && !cob.valor && <p className="pequeno suave centro">QR da maquininha: confira o valor no visor do caixa e digite aqui.</p>}
        <div className="chips" style={{ justifyContent: 'center' }}>
          {(['USDT', 'USDC'] as const).map((m) => (
            <button key={m} className={'chip' + (moeda === m ? ' ativo' : '')} onClick={() => { setMoeda(m); localStorage.setItem('moeda_pag', m); }}>Pagar com {m}</button>
          ))}
        </div>
        {brlNum > 0 && (
          <div className="linha-info"><span className="suave">Sai da sua carteira</span><b>≈ {usdNum.toFixed(2).replace('.', ',')} {moeda}</b></div>
        )}
        <div className="linha-info"><span className="suave">Dólar agora</span><span>{brl(dolar)}</span></div>
        <div className="linha-info"><span className="suave">Seu saldo em {moeda}</span><span>{usd(saldoStable)}</span></div>
      </div>
      {cat === 'Combustível' && (
        <div className="campo">
          <label>Quantos litros? (o assistente usa para achar o posto mais barato)</label>
          <input className="entrada" inputMode="decimal" value={litros} onChange={(e) => setLitros(e.target.value)} placeholder="Ex.: 30" />
        </div>
      )}

      {etapa === 'conferir' ? (
        <button className="botao" disabled={!brlNum || !cob.crcOk} onClick={() => setEtapa('pagar')}>Continuar</button>
      ) : (
        <>
          <div className="cartao destaque pequeno">
            Quem liquida o Pix é o seu parceiro autorizado (<b>{p.nome}</b>). O código já está copiado: no app dele, toque em <b>Pix copia e cola</b>, cole e confirme com {moeda}.
          </div>
          <a className="botao" href={p.link} target="_blank" rel="noreferrer" onClick={() => copiar(cob.bruto, 'Código Pix copiado')}><Icone n="externo" /> Copiar e abrir {p.nome}</a>
          <button className="botao ouro" onClick={registrar}><Icone n="check" /> Já paguei, anotar</button>
          {saldoStable < usdNum && (
            <button className="botao secundario" onClick={() => abrir('enviar', MOEDAS.find((m) => m.chave === `sol:${moeda}`))}>Mandar {moeda} do Vortyx para o {p.nome}</button>
          )}
        </>
      )}
    </div>
  );
}

// ---------- Cobrar / depositar com QR Code Pix ----------
export function Cobrar() {
  const { voltar, sessao, abrir } = useApp();
  const [chave, setChave] = useState(localStorage.getItem('pix_chave') || '');
  const [nome, setNome] = useState(localStorage.getItem('pix_nome') || sessao.dados.nome || '');
  const [cidade, setCidade] = useState(localStorage.getItem('pix_cidade') || '');
  const [valor, setValor] = useState('');
  const [codigo, setCodigo] = useState('');
  const [config, setConfig] = useState(!localStorage.getItem('pix_chave'));

  const gerar = () => {
    const v = Number(valor.replace(/\./g, '').replace(',', '.')) || undefined;
    setCodigo(gerarPix({ chave, nome, cidade, valor: v, txid: 'VTX' + Date.now().toString(36).toUpperCase() }));
  };
  const salvar = () => {
    if (!chave.trim()) return toast('Coloque a chave Pix');
    if (!nome.trim()) return toast('Coloque o nome que aparece para quem paga');
    if (!cidade.trim()) return toast('Coloque a cidade');
    localStorage.setItem('pix_chave', chave.trim());
    localStorage.setItem('pix_nome', nome.trim());
    localStorage.setItem('pix_cidade', cidade.trim());
    setConfig(false);
  };

  if (config)
    return (
      <div className="tela sem-menu">
        <Topo titulo="Receber com Pix" voltar={voltar} />
        <div className="cartao destaque pequeno">
          Use a <b>chave Pix da sua conta no parceiro</b> (ex.: a conta Pix que a Bitget Wallet, Binance ou Oobit te dá). O dinheiro cai lá em reais e vira USDT/USDC; depois você manda para o Vortyx.
        </div>
        <div className="campo"><label>Chave Pix de recebimento</label><input className="entrada" value={chave} onChange={(e) => setChave(e.target.value)} placeholder="CPF, e-mail, celular ou chave aleatória" /></div>
        <div className="campo"><label>Nome que aparece para quem paga</label><input className="entrada" value={nome} onChange={(e) => setNome(e.target.value)} /></div>
        <div className="campo"><label>Cidade</label><input className="entrada" value={cidade} onChange={(e) => setCidade(e.target.value)} /></div>
        <button className="botao" onClick={salvar}>Salvar</button>
      </div>
    );

  return (
    <div className="tela sem-menu">
      <Topo titulo="Receber" voltar={voltar} direita={<button className="voltar" onClick={() => setConfig(true)} aria-label="Ajustar"><Icone n="chave" /></button>} />
      <div className="chips">
        <button className="chip ativo">Pix (reais)</button>
        <button className="chip" onClick={() => abrir('receber', MOEDAS.find((m) => m.chave === 'sol:USDT'))}>Cripto (USDT/USDC)</button>
      </div>
      {!codigo ? (
        <>
          <div className="cartao">
            <div className="pequeno suave centro">Quanto quer receber? (deixe vazio para a pessoa escolher)</div>
            <input className="valor-grande" inputMode="decimal" value={valor} onChange={(e) => setValor(e.target.value)} placeholder="R$ 0,00" autoFocus />
          </div>
          <button className="botao" onClick={gerar}>Gerar QR Code</button>
        </>
      ) : (
        <>
          <QR texto={codigo} />
          <div className="centro" style={{ fontSize: 26, fontWeight: 800 }}>{valor ? brl(Number(valor.replace(/\./g, '').replace(',', '.'))) : 'Valor livre'}</div>
          <p className="centro suave pequeno">{nome ? nome + ' · ' : ''}chave {chave}</p>
          <button className="botao" onClick={() => copiar(codigo, 'Pix copia e cola copiado')}><Icone n="copiar" /> Copiar Pix copia e cola</button>
          {'share' in navigator && <button className="botao secundario" onClick={() => navigator.share({ text: codigo }).catch(() => {})}><Icone n="compartilhar" /> Mandar por WhatsApp</button>}
          <button className="botao secundario" onClick={() => { setCodigo(''); setValor(''); }}>Novo valor</button>
        </>
      )}
    </div>
  );
}
