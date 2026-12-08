// Comunidade descentralizada pelo protocolo Nostr: postagens assinadas com a sua chave, guardadas em vários
// servidores públicos e gratuitos (relays). Ninguém precisa de cadastro e nenhuma empresa pode apagar o grupo.
import { schnorr } from '@noble/curves/secp256k1.js';
import { sha256 } from '@noble/hashes/sha2.js';
import { bytesToHex, hexToBytes, utf8ToBytes } from '@noble/hashes/utils.js';

export const RELAYS = ['wss://relay.damus.io', 'wss://nos.lol', 'wss://relay.primal.net', 'wss://relay.nostr.band'];
export interface Evento { id: string; pubkey: string; created_at: number; kind: number; tags: string[][]; content: string; sig: string }

// chave Nostr própria, derivada da carteira (mesmas 12 palavras recuperam o perfil)
export function chaveNostr(semente: Uint8Array): { priv: Uint8Array; pub: string } {
  const priv = sha256(new Uint8Array([...semente, ...utf8ToBytes('vortyx-nostr')]));
  return { priv, pub: bytesToHex(schnorr.getPublicKey(priv)) };
}
export function assinar(priv: Uint8Array, kind: number, content: string, tags: string[][]): Evento {
  const pubkey = bytesToHex(schnorr.getPublicKey(priv));
  const created_at = Math.floor(Date.now() / 1000);
  const id = bytesToHex(sha256(utf8ToBytes(JSON.stringify([0, pubkey, created_at, kind, tags, content]))));
  const sig = bytesToHex(schnorr.sign(hexToBytes(id), priv));
  return { id, pubkey, created_at, kind, tags, content, sig };
}
export function confere(e: Evento): boolean {
  try {
    const id = bytesToHex(sha256(utf8ToBytes(JSON.stringify([0, e.pubkey, e.created_at, e.kind, e.tags, e.content]))));
    return id === e.id && schnorr.verify(hexToBytes(e.sig), hexToBytes(e.id), hexToBytes(e.pubkey));
  } catch { return false; }
}
export const tagDe = (simbolo: string) => simbolo.toLowerCase().replace(/[^a-z0-9]/g, '');

export async function publicar(e: Evento, ms = 6000): Promise<number> {
  const r = await Promise.all(RELAYS.map((u) => new Promise<boolean>((ok) => {
    let ws: WebSocket; const t = setTimeout(() => { try { ws.close(); } catch { /* */ } ok(false); }, ms);
    try {
      ws = new WebSocket(u);
      ws.onopen = () => ws.send(JSON.stringify(['EVENT', e]));
      ws.onmessage = (m) => { try { const d = JSON.parse(m.data); if (d[0] === 'OK' && d[1] === e.id) { clearTimeout(t); ws.close(); ok(!!d[2]); } } catch { /* */ } };
      ws.onerror = () => { clearTimeout(t); ok(false); };
    } catch { clearTimeout(t); ok(false); }
  })));
  return r.filter(Boolean).length;
}
export async function feed(tag: string, ms = 5000): Promise<Evento[]> {
  const vistos = new Map<string, Evento>();
  await Promise.all(RELAYS.map((u) => new Promise<void>((fim) => {
    let ws: WebSocket; const t = setTimeout(() => { try { ws.close(); } catch { /* */ } fim(); }, ms);
    try {
      ws = new WebSocket(u);
      ws.onopen = () => ws.send(JSON.stringify(['REQ', 'v', { kinds: [1], '#t': [tag], limit: 60 }]));
      ws.onmessage = (m) => { try { const d = JSON.parse(m.data); if (d[0] === 'EVENT' && d[2] && !vistos.has(d[2].id) && confere(d[2])) vistos.set(d[2].id, d[2]); if (d[0] === 'EOSE') { clearTimeout(t); ws.close(); fim(); } } catch { /* */ } };
      ws.onerror = () => { clearTimeout(t); fim(); };
    } catch { clearTimeout(t); fim(); }
  })));
  return [...vistos.values()].sort((a, b) => b.created_at - a.created_at);
}

// Divulgação nas redes: links prontos (abrem o app da rede já com o texto)
export function divulgar(texto: string, link: string) {
  const t = encodeURIComponent(texto), l = encodeURIComponent(link), tl = encodeURIComponent(`${texto} ${link}`);
  return [
    { n: 'X (Twitter)', u: `https://x.com/intent/post?text=${t}&url=${l}` },
    { n: 'Telegram', u: `https://t.me/share/url?url=${l}&text=${t}` },
    { n: 'WhatsApp', u: `https://wa.me/?text=${tl}` },
    { n: 'Facebook', u: `https://www.facebook.com/sharer/sharer.php?u=${l}` },
    { n: 'Reddit', u: `https://www.reddit.com/submit?url=${l}&title=${t}` },
  ];
}
