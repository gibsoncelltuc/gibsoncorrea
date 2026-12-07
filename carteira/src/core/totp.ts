// Código de 6 dígitos (Google Authenticator, Authy, Microsoft Authenticator)
import { hmac } from '@noble/hashes/hmac.js';
import { sha1 } from '@noble/hashes/legacy.js';
import { base32 } from '@scure/base';

export function novoSegredo(): string {
  const u = new Uint8Array(20);
  crypto.getRandomValues(u);
  return base32.encode(u).replace(/=+$/, '');
}

function pad(s: string) {
  return s + '='.repeat((8 - (s.length % 8)) % 8);
}

export function codigo(segredo: string, tempo = Date.now()): string {
  const chave = base32.decode(pad(segredo.toUpperCase()));
  let contador = Math.floor(tempo / 1000 / 30);
  const msg = new Uint8Array(8);
  for (let i = 7; i >= 0; i--) {
    msg[i] = contador & 0xff;
    contador = Math.floor(contador / 256);
  }
  const h = hmac(sha1, chave, msg);
  const o = h[h.length - 1] & 0xf;
  const n = ((h[o] & 0x7f) << 24) | (h[o + 1] << 16) | (h[o + 2] << 8) | h[o + 3];
  return String(n % 1_000_000).padStart(6, '0');
}

export function confere(segredo: string, digitado: string): boolean {
  const d = digitado.replace(/\D/g, '');
  const agora = Date.now();
  return [-1, 0, 1].some((j) => codigo(segredo, agora + j * 30000) === d);
}

export function linkApp(segredo: string, nome: string): string {
  return `otpauth://totp/Vortyx:${encodeURIComponent(nome || 'carteira')}?secret=${segredo}&issuer=Vortyx&digits=6&period=30`;
}
