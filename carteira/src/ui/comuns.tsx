import { useEffect, useRef, useState, type ReactNode } from 'react';
import QRCode from 'qrcode';
import jsQR from 'jsqr';

const P: Record<string, string> = {
  casa: 'M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6h-6v6H4a1 1 0 01-1-1z',
  grafico: 'M4 19h16M6 16l4-5 3 3 5-7',
  troca: 'M7 7h12l-3-3M17 17H5l3 3',
  jornal: 'M5 5h11v14H6a1 1 0 01-1-1zM16 9h3v9a1 1 0 01-1 1h-2M8 9h5M8 12h5M8 15h3',
  mais: 'M5 12h.01M12 12h.01M19 12h.01',
  receber: 'M12 4v12m0 0l-5-5m5 5l5-5M5 20h14',
  enviar: 'M12 20V8m0 0l-5 5m5-5l5 5M5 4h14',
  pix: 'M12 3l4 4-4 4-4-4zM12 13l4 4-4 4-4-4zM3 12l4-4 4 4-4 4zM13 12l4-4 4 4-4 4z',
  olho: 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zm10 3a3 3 0 100-6 3 3 0 000 6z',
  olhoFechado: 'M3 3l18 18M10.6 5.1A10 10 0 0112 5c6 0 10 7 10 7a17 17 0 01-3.2 3.9M6.6 6.6C3.9 8.4 2 12 2 12s4 7 10 7a9.6 9.6 0 004.4-1',
  voltar: 'M15 5l-7 7 7 7',
  copiar: 'M9 9h10v10H9zM5 15V5h10',
  compartilhar: 'M12 3v12M7 8l5-5 5 5M5 14v5a1 1 0 001 1h12a1 1 0 001-1v-5',
  camera: 'M4 8h3l2-3h6l2 3h3v11H4zM12 16a3 3 0 100-6 3 3 0 000 6z',
  mic: 'M12 3a3 3 0 013 3v6a3 3 0 01-6 0V6a3 3 0 013-3zM5 11a7 7 0 0014 0M12 18v3',
  digital: 'M12 11v3m-4-5a4 4 0 018 0v4a8 8 0 01-1 4M8 12v2a6 6 0 001.5 4M4.5 9a8 8 0 0115 0M4 13v1a10 10 0 002 6',
  cadeado: 'M6 11h12v9H6zM8 11V7a4 4 0 018 0v4',
  escudo: 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z',
  sino: 'M6 16V11a6 6 0 0112 0v5l2 2H4zM10 20a2 2 0 004 0',
  cartao: 'M3 6h18v12H3zM3 10h18M7 15h4',
  pessoas: 'M9 11a3 3 0 100-6 3 3 0 000 6zM3 20a6 6 0 0112 0M16 11a3 3 0 100-6M21 20a6 6 0 00-4-5.6',
  baixar: 'M12 4v11m0 0l-4-4m4 4l4-4M5 20h14',
  lixo: 'M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13',
  check: 'M5 12l5 5 9-10',
  alerta: 'M12 3l10 18H2zM12 10v4M12 17v.01',
  busca: 'M11 18a7 7 0 100-14 7 7 0 000 14zM20 20l-4-4',
  relogio: 'M12 21a9 9 0 100-18 9 9 0 000 18zM12 7v5l3 2',
  fogo: 'M12 21c4 0 7-3 7-7 0-5-5-7-5-11-3 2-4 5-4 7-1-1-2-2-2-3-2 2-3 4-3 7 0 4 3 7 7 7z',
  chave: 'M14 10a4 4 0 10-3.5 4L5 19.5V21h3v-2h2v-2h2l1.5-1.5A4 4 0 0014 10zM15.5 8.5h.01',
  x: 'M6 6l12 12M18 6L6 18',
  externo: 'M14 4h6v6M20 4l-9 9M18 14v5H5V6h5',
  info: 'M12 21a9 9 0 100-18 9 9 0 000 18zM12 11v5M12 8v.01',
  qr: 'M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h2v2h-2zM18 18h2v2h-2zM14 18h2M18 14h2',
  carteira: 'M3 7h15a3 3 0 013 3v8a2 2 0 01-2 2H5a2 2 0 01-2-2zM3 7l12-4v4M16 14h.01',
  sair: 'M15 4h4v16h-4M10 8l-4 4 4 4M6 12h11',
  robo: 'M12 3v3M7 6h10a2 2 0 012 2v9a2 2 0 01-2 2H7a2 2 0 01-2-2V8a2 2 0 012-2zM9.5 11v1M14.5 11v1M9 15.5h6M3 11v3M21 11v3',
  engrenagem: 'M12 15a3 3 0 100-6 3 3 0 000 6zM19.4 15a1.7 1.7 0 00.3 1.8l.1.1a2 2 0 11-2.8 2.8l-.1-.1a1.7 1.7 0 00-1.8-.3 1.7 1.7 0 00-1 1.5V21a2 2 0 11-4 0v-.1a1.7 1.7 0 00-1.1-1.5 1.7 1.7 0 00-1.8.3l-.1.1a2 2 0 11-2.8-2.8l.1-.1a1.7 1.7 0 00.3-1.8 1.7 1.7 0 00-1.5-1H3a2 2 0 110-4h.1a1.7 1.7 0 001.5-1.1 1.7 1.7 0 00-.3-1.8l-.1-.1a2 2 0 112.8-2.8l.1.1a1.7 1.7 0 001.8.3H9a1.7 1.7 0 001-1.5V3a2 2 0 114 0v.1a1.7 1.7 0 001 1.5 1.7 1.7 0 001.8-.3l.1-.1a2 2 0 112.8 2.8l-.1.1a1.7 1.7 0 00-.3 1.8V9a1.7 1.7 0 001.5 1H21a2 2 0 110 4h-.1a1.7 1.7 0 00-1.5 1z',
};

export function Icone({ n, t = 24, cor = 'currentColor', g = 2 }: { n: keyof typeof P | string; t?: number; cor?: string; g?: number }) {
  return (
    <svg width={t} height={t} viewBox="0 0 24 24" fill="none" stroke={cor} strokeWidth={g} strokeLinecap="round" strokeLinejoin="round" aria-hidden>
      <path d={P[n] || P.info} />
    </svg>
  );
}

const CORES: Record<string, [string, string]> = {
  BTC: ['#F7931A', '#fff'], ETH: ['#627EEA', '#fff'], SOL: ['#14F195', '#0b0f17'], USDT: ['#26A17B', '#fff'],
  USDC: ['#2775CA', '#fff'], BNB: ['#F3BA2F', '#1b1300'], POL: ['#8247E5', '#fff'],
};
const SIMB: Record<string, string> = { BTC: '₿', ETH: 'Ξ', SOL: '◎', USDT: '₮', USDC: '$', BNB: 'B', POL: 'P' };
const COR_REDE: Record<string, string> = { eth: '#627EEA', bsc: '#F3BA2F', polygon: '#8247E5', base: '#0052FF', sol: '#14F195', btc: '#F7931A' };

export function Logo({ simbolo, img, rede, t = 42 }: { simbolo: string; img?: string; rede?: string; t?: number }) {
  const [falhou, setFalhou] = useState(false);
  const [bg, fg] = CORES[simbolo] || ['#2b3546', '#eef2f8'];
  const mostraSelo = rede && !(rede === 'btc' && simbolo === 'BTC') && !(rede === 'eth' && simbolo === 'ETH') && !(rede === 'sol' && simbolo === 'SOL');
  return (
    <div className="logo" style={{ width: t, height: t, background: bg, color: fg, fontSize: t * 0.42 }}>
      {img && !falhou ? <img src={img} alt="" onError={() => setFalhou(true)} referrerPolicy="no-referrer" /> : SIMB[simbolo] || simbolo.slice(0, 3)}
      {mostraSelo && <span className="selo" style={{ background: COR_REDE[rede!] }} />}
    </div>
  );
}

export function Topo({ titulo, voltar, direita }: { titulo: string; voltar?: () => void; direita?: ReactNode }) {
  return (
    <div className="topo">
      {voltar && (
        <button className="voltar" onClick={voltar} aria-label="Voltar">
          <Icone n="voltar" />
        </button>
      )}
      <h1>{titulo}</h1>
      {direita}
    </div>
  );
}

export function Folha({ aberta, fechar, titulo, children }: { aberta: boolean; fechar: () => void; titulo?: string; children: ReactNode }) {
  if (!aberta) return null;
  return (
    <div className="fundo-modal" onClick={fechar}>
      <div className="folha" onClick={(e) => e.stopPropagation()}>
        <div className="alca" />
        {titulo && <h3>{titulo}</h3>}
        {children}
      </div>
    </div>
  );
}

let avisar: (t: string) => void = () => {};
export const toast = (t: string) => avisar(t);
export function Toasts() {
  const [msg, setMsg] = useState('');
  useEffect(() => {
    let tm: number;
    avisar = (t) => {
      setMsg(t);
      clearTimeout(tm);
      tm = window.setTimeout(() => setMsg(''), 2600);
    };
  }, []);
  return msg ? <div className="toast">{msg}</div> : null;
}

export async function copiar(t: string, aviso = 'Copiado!') {
  try {
    await navigator.clipboard.writeText(t);
  } catch {
    const a = document.createElement('textarea');
    a.value = t;
    document.body.appendChild(a);
    a.select();
    document.execCommand('copy');
    a.remove();
  }
  toast(aviso);
}

export function QR({ texto }: { texto: string }) {
  const [url, setUrl] = useState('');
  useEffect(() => {
    QRCode.toDataURL(texto, { margin: 0, width: 440, errorCorrectionLevel: 'M' }).then(setUrl);
  }, [texto]);
  return <div className="qr">{url ? <img src={url} alt="QR Code" /> : <span className="carregando" style={{ color: '#000' }} />}</div>;
}

export function Interruptor({ ligado, mudar }: { ligado: boolean; mudar: (v: boolean) => void }) {
  return <button className={'interruptor' + (ligado ? ' ligado' : '')} onClick={() => mudar(!ligado)} role="switch" aria-checked={ligado} />;
}

export function Carregando({ texto }: { texto?: string }) {
  return (
    <div className="centro suave" style={{ padding: 30 }}>
      <span className="carregando" /> {texto && <p>{texto}</p>}
    </div>
  );
}

// Lê QR Code pela câmera
export function LeitorQR({ aberto, fechar, lido }: { aberto: boolean; fechar: () => void; lido: (t: string) => void }) {
  const v = useRef<HTMLVideoElement>(null);
  const [erro, setErro] = useState('');
  useEffect(() => {
    if (!aberto) return;
    let stream: MediaStream | null = null;
    let parar = false;
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d', { willReadFrequently: true })!;
    (async () => {
      try {
        stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } });
        if (!v.current) return;
        v.current.srcObject = stream;
        await v.current.play();
        const ler = () => {
          if (parar || !v.current) return;
          const w = v.current.videoWidth, h = v.current.videoHeight;
          if (w && h) {
            canvas.width = w;
            canvas.height = h;
            ctx.drawImage(v.current, 0, 0, w, h);
            const r = jsQR(ctx.getImageData(0, 0, w, h).data, w, h);
            if (r?.data) {
              lido(r.data);
              fechar();
              return;
            }
          }
          requestAnimationFrame(ler);
        };
        ler();
      } catch {
        setErro('Não consegui abrir a câmera. Libere a câmera para este app nas configurações do celular.');
      }
    })();
    return () => {
      parar = true;
      stream?.getTracks().forEach((t) => t.stop());
    };
  }, [aberto]);
  return (
    <Folha aberta={aberto} fechar={fechar} titulo="Aponte para o QR Code">
      {erro ? <p className="vermelho">{erro}</p> : (
        <div className="camera">
          <video ref={v} playsInline muted />
          <div className="mira" />
        </div>
      )}
      <button className="botao secundario" style={{ marginTop: 14 }} onClick={fechar}>Fechar</button>
    </Folha>
  );
}

// Ditado por voz (Chrome/Android e Safari/iPhone)
type Reconhecedor = { lang: string; interimResults: boolean; continuous: boolean; start: () => void; stop: () => void; onresult: (e: { results: ArrayLike<ArrayLike<{ transcript: string }>> }) => void; onend: () => void; onerror: () => void };

export function vozDisponivel() {
  const w = window as unknown as { SpeechRecognition?: unknown; webkitSpeechRecognition?: unknown };
  return !!(w.SpeechRecognition || w.webkitSpeechRecognition);
}

export function Microfone({ ouviu }: { ouviu: (t: string) => void }) {
  const [ouvindo, setOuvindo] = useState(false);
  const rec = useRef<Reconhecedor | null>(null);
  if (!vozDisponivel()) return null;
  const alternar = () => {
    if (ouvindo) {
      rec.current?.stop();
      return;
    }
    const w = window as unknown as { SpeechRecognition?: new () => Reconhecedor; webkitSpeechRecognition?: new () => Reconhecedor };
    const R = (w.SpeechRecognition || w.webkitSpeechRecognition)!;
    const r = new R();
    r.lang = 'pt-BR';
    r.interimResults = false;
    r.continuous = false;
    r.onresult = (e) => {
      const t = Array.from(e.results).map((x) => x[0].transcript).join(' ');
      ouviu(t);
    };
    r.onend = () => setOuvindo(false);
    r.onerror = () => {
      setOuvindo(false);
      toast('Não entendi. Tente de novo ou digite.');
    };
    rec.current = r;
    setOuvindo(true);
    r.start();
  };
  return (
    <button type="button" className={'mic' + (ouvindo ? ' ouvindo' : '')} onClick={alternar} aria-label="Falar">
      <Icone n="mic" />
    </button>
  );
}

export function Senha({ valor, mudar, rotulo, auto }: { valor: string; mudar: (v: string) => void; rotulo: string; auto?: boolean }) {
  const [ver, setVer] = useState(false);
  return (
    <div className="campo">
      <label>{rotulo}</label>
      <div className="com-botao">
        <input className="entrada" type={ver ? 'text' : 'password'} value={valor} onChange={(e) => mudar(e.target.value)} autoFocus={auto} autoComplete="current-password" />
        <button type="button" className="mini" onClick={() => setVer(!ver)} aria-label="Mostrar senha">
          <Icone n={ver ? 'olhoFechado' : 'olho'} />
        </button>
      </div>
    </div>
  );
}

export function Sparkline({ dados, cor }: { dados: number[]; cor: string }) {
  if (!dados?.length) return null;
  const pts = dados.filter((_, i) => i % 4 === 0);
  const min = Math.min(...pts), max = Math.max(...pts);
  const d = pts.map((v, i) => `${(i / (pts.length - 1)) * 70},${24 - ((v - min) / (max - min || 1)) * 22}`).join(' ');
  return (
    <svg width="70" height="26" viewBox="0 0 70 26">
      <polyline points={d} fill="none" stroke={cor} strokeWidth="1.8" strokeLinejoin="round" />
    </svg>
  );
}
