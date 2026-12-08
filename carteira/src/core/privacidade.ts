// Privacidade: mostra o que os sites enxergam de você e acha vazamentos.
// Um app web não consegue ser VPN nem Tor (o navegador não deixa); por isso o Vortyx VERIFICA se a sua VPN está funcionando.

export interface MeuIP { ip: string; pais: string; codigo: string; cidade: string; provedor: string; fuso?: string }
export async function meuIP(): Promise<MeuIP> {
  try {
    const r = await fetch('https://ipwho.is/'); const d = await r.json();
    if (d.success) return { ip: d.ip, pais: d.country, codigo: d.country_code, cidade: d.city, provedor: d.connection?.isp || d.connection?.org || '', fuso: d.timezone?.id };
  } catch { /* tenta o outro */ }
  const d = await (await fetch('https://api.ipify.org?format=json')).json();
  return { ip: d.ip, pais: '?', codigo: '', cidade: '?', provedor: '' };
}

// WebRTC (chamadas de vídeo do navegador) pode revelar o IP real mesmo com VPN.
export async function ipsWebRTC(ms = 4000): Promise<string[]> {
  if (typeof RTCPeerConnection === 'undefined') return [];
  const ips = new Set<string>();
  const pc = new RTCPeerConnection({ iceServers: [{ urls: 'stun:stun.l.google.com:19302' }] });
  pc.createDataChannel('x');
  pc.onicecandidate = (e) => {
    const c = e.candidate?.candidate; if (!c) return;
    const m = c.match(/(\d{1,3}(?:\.\d{1,3}){3}|[0-9a-f]{1,4}(?::[0-9a-f]{0,4}){2,7})/i);
    if (m && !/^(10|127|192\.168|172\.(1[6-9]|2\d|3[01])|100\.(6[4-9]|[7-9]\d|1[01]\d|12[0-7]))\./.test(m[1]) && !/^(fe80|fc|fd|::1)/i.test(m[1]) && !m[1].endsWith('.local')) ips.add(m[1]);
  };
  await pc.setLocalDescription(await pc.createOffer());
  await new Promise((r) => setTimeout(r, ms));
  pc.close();
  return [...ips];
}

export interface Diagnostico { ip: MeuIP; webrtc: string[]; vazaWebRTC: boolean; fusoAparelho: string; fusoBate: boolean; idioma: string; nota: number; dicas: string[] }
export async function diagnosticar(): Promise<Diagnostico> {
  const [ip, webrtc] = await Promise.all([meuIP(), ipsWebRTC()]);
  const fusoAparelho = Intl.DateTimeFormat().resolvedOptions().timeZone;
  const vazaWebRTC = webrtc.some((x) => x !== ip.ip);
  const desvio = (tz: string) => { try { const d = new Date(); return Math.round((new Date(d.toLocaleString('en-US', { timeZone: tz })).getTime() - new Date(d.toLocaleString('en-US', { timeZone: 'UTC' })).getTime()) / 6e4); } catch { return NaN; } };
  const fusoBate = !ip.fuso || Math.abs(desvio(ip.fuso) - desvio(fusoAparelho)) < 60;
  const dicas: string[] = [];
  let nota = 100;
  if (ip.codigo === 'BR') { nota -= 40; dicas.push('Seu IP mostra que você está no Brasil. Ligue uma VPN para aparecer em outro país.'); }
  if (vazaWebRTC) { nota -= 30; dicas.push('O WebRTC está mostrando outro IP (pode ser o real). No navegador, bloqueie o WebRTC ou use o Brave/Tor.'); }
  if (!fusoBate) { nota -= 15; dicas.push(`O fuso do aparelho (${fusoAparelho}) não bate com o país do IP (${ip.pais}). Sites usam isso para descobrir onde você está.`); }
  if (navigator.language.startsWith('pt-BR') && ip.codigo !== 'BR') { nota -= 5; dicas.push('O idioma do navegador (português do Brasil) também dá uma pista da sua origem.'); }
  if (!dicas.length) dicas.push('Nenhum vazamento encontrado. Continue usando a VPN ligada.');
  return { ip, webrtc, vazaWebRTC, fusoAparelho, fusoBate, idioma: navigator.language, nota: Math.max(0, nota), dicas };
}

// ---------- Navegador seguro: anti-golpe de link ----------
export const CONFIAVEIS = [
  'jup.ag', 'raydium.io', 'pump.fun', 'dexscreener.com', 'birdeye.so', 'solscan.io', 'rugcheck.xyz', 'phantom.com', 'meteora.ag', 'orca.so',
  'binance.com', 'okx.com', 'coingecko.com', 'x.com', 'twitter.com', 'instagram.com', 'tiktok.com', 'youtube.com', 't.me', 'telegram.org',
  'discord.com', 'facebook.com', 'whatsapp.com', 'torproject.org', 'mullvad.net', 'proton.me', 'brave.com', 'github.com', 'magiceden.io', 'tensor.trade', 'protonvpn.com', 'orbot.app', 'browserleaks.com', 'solana.com', 'adguard-dns.com', 'raydium.io',
];
function dist(a: string, b: string) {
  const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
  for (let j = 1; j <= b.length; j++) d[0][j] = j;
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
  return d[a.length][b.length];
}
export interface Checagem { url: string; dominio: string; nivel: 'ok' | 'atencao' | 'perigo'; motivo: string }
export function checarLink(entrada: string): Checagem {
  let t = entrada.trim();
  if (!/^https?:\/\//i.test(t)) t = 'https://' + t;
  let u: URL;
  try { u = new URL(t); } catch { return { url: t, dominio: '', nivel: 'perigo', motivo: 'Endereço inválido' }; }
  const dom = u.hostname.toLowerCase().replace(/^www\./, '');
  if (u.protocol !== 'https:') return { url: u.href, dominio: dom, nivel: 'perigo', motivo: 'Site sem cadeado (http). Não coloque dados nem conecte carteira.' };
  if (/xn--/.test(dom)) return { url: u.href, dominio: dom, nivel: 'perigo', motivo: 'Endereço com letras disfarçadas (truque comum de golpe).' };
  const exato = CONFIAVEIS.find((c) => dom === c || dom.endsWith('.' + c));
  if (exato) return { url: u.href, dominio: dom, nivel: 'ok', motivo: 'Site conhecido e verdadeiro.' };
  const base = dom.split('.').slice(-2).join('.');
  const corpo = dom.split('.').slice(0, -1).join('').replace(/[^a-z0-9]/g, ''); // "jup-ag.com" -> "jupag"
  const parecido = CONFIAVEIS.find((c) => {
    const k = c.split('.')[0], b = base.split('.')[0], junto = c.replace(/\./g, '');
    return (dist(base, c) <= 2 || (b.includes(k) && k.length >= 4) || (junto.length >= 5 && corpo.includes(junto))) && base !== c;
  });
  if (parecido) return { url: u.href, dominio: dom, nivel: 'perigo', motivo: `Parece "${parecido}", mas NÃO é. Imitação de site é o golpe nº 1 de cripto.` };
  if (/airdrop|claim|free-?mint|wallet-?connect|verify|giveaway|bonus/i.test(dom)) return { url: u.href, dominio: dom, nivel: 'perigo', motivo: 'Nome típico de golpe (airdrop/claim/verify). Nunca conecte a carteira.' };
  return { url: u.href, dominio: dom, nivel: 'atencao', motivo: 'Site desconhecido. Não digite suas 12 palavras em lugar nenhum.' };
}
