// Cofre criptografado. Nada sai do aparelho.
// - Uma chave aleatória (DK) cifra os dados (frase de 12 palavras etc.) com AES-256-GCM.
// - A DK fica guardada embrulhada pela senha (scrypt) e, se o aparelho permitir, pela biometria (passkey PRF).
// - O kit de recuperação cifra a frase com a "frase da memória" (scrypt pesado).
import { scryptAsync } from '@noble/hashes/scrypt.js';
import { hkdf } from '@noble/hashes/hkdf.js';
import { sha256 } from '@noble/hashes/sha2.js';
import { base64 } from '@scure/base';

const CHAVE = 'cofre_v1';
const enc = new TextEncoder();
const dec = new TextDecoder();

export interface Dados {
  frase: string;
  nome: string;
  totp?: string; // segredo base32 do código de 6 dígitos
}

interface Embrulho { iv: string; ct: string }
interface Arquivo {
  v: 1;
  sal: string;
  n: number;
  senha: Embrulho;
  bio?: { cred: string; sal: string; emb: Embrulho };
  dados: Embrulho;
}

function aleatorio(n: number): Uint8Array {
  const b = new Uint8Array(n);
  crypto.getRandomValues(b);
  return b;
}

const buf = (u: Uint8Array) => u as unknown as BufferSource;

async function cifrar(chave: Uint8Array, texto: Uint8Array): Promise<Embrulho> {
  const iv = aleatorio(12);
  const k = await crypto.subtle.importKey('raw', buf(chave), 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: buf(iv) }, k, buf(texto)));
  return { iv: base64.encode(iv), ct: base64.encode(ct) };
}

async function decifrar(chave: Uint8Array, e: Embrulho): Promise<Uint8Array> {
  const k = await crypto.subtle.importKey('raw', buf(chave), 'AES-GCM', false, ['decrypt']);
  const pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: buf(base64.decode(e.iv)) }, k, buf(base64.decode(e.ct)));
  return new Uint8Array(pt);
}

async function chaveDaSenha(senha: string, sal: Uint8Array, N: number) {
  return scryptAsync(enc.encode(senha.normalize('NFKC')), sal, { N, r: 8, p: 1, dkLen: 32 });
}

export function existeCofre(): boolean {
  return !!localStorage.getItem(CHAVE);
}

function ler(): Arquivo {
  const t = localStorage.getItem(CHAVE);
  if (!t) throw new Error('Nenhuma carteira neste aparelho');
  return JSON.parse(t);
}

export class Sessao {
  private dk: Uint8Array;
  dados: Dados;
  constructor(dk: Uint8Array, dados: Dados) {
    this.dk = dk;
    this.dados = dados;
  }

  async salvar(novos: Partial<Dados>) {
    this.dados = { ...this.dados, ...novos };
    const a = ler();
    a.dados = await cifrar(this.dk, enc.encode(JSON.stringify(this.dados)));
    localStorage.setItem(CHAVE, JSON.stringify(a));
  }

  async trocarSenha(nova: string) {
    const a = ler();
    const sal = aleatorio(16);
    a.sal = base64.encode(sal);
    a.senha = await cifrar(await chaveDaSenha(nova, sal, a.n), this.dk);
    localStorage.setItem(CHAVE, JSON.stringify(a));
  }

  async ligarBiometria(cred: string, salPrf: Uint8Array, segredo: Uint8Array) {
    const a = ler();
    const k = hkdf(sha256, segredo, salPrf, enc.encode('cofre-bio'), 32);
    a.bio = { cred, sal: base64.encode(salPrf), emb: await cifrar(k, this.dk) };
    localStorage.setItem(CHAVE, JSON.stringify(a));
  }

  desligarBiometria() {
    const a = ler();
    delete a.bio;
    localStorage.setItem(CHAVE, JSON.stringify(a));
  }
}

export async function criarCofre(senha: string, dados: Dados, N = 1 << 16): Promise<Sessao> {
  const dk = aleatorio(32);
  const sal = aleatorio(16);
  const a: Arquivo = {
    v: 1,
    sal: base64.encode(sal),
    n: N,
    senha: await cifrar(await chaveDaSenha(senha, sal, N), dk),
    dados: await cifrar(dk, enc.encode(JSON.stringify(dados))),
  };
  localStorage.setItem(CHAVE, JSON.stringify(a));
  return new Sessao(dk, dados);
}

export async function abrirComSenha(senha: string): Promise<Sessao> {
  const a = ler();
  let dk: Uint8Array;
  try {
    dk = await decifrar(await chaveDaSenha(senha, base64.decode(a.sal), a.n), a.senha);
  } catch {
    throw new Error('Senha errada');
  }
  return new Sessao(dk, JSON.parse(dec.decode(await decifrar(dk, a.dados))));
}

export function infoBiometria(): { cred: string; sal: Uint8Array } | null {
  if (!existeCofre()) return null;
  const a = ler();
  return a.bio ? { cred: a.bio.cred, sal: base64.decode(a.bio.sal) } : null;
}

export async function abrirComBiometria(segredo: Uint8Array): Promise<Sessao> {
  const a = ler();
  if (!a.bio) throw new Error('Biometria não ligada');
  const k = hkdf(sha256, segredo, base64.decode(a.bio.sal), enc.encode('cofre-bio'), 32);
  const dk = await decifrar(k, a.bio.emb);
  return new Sessao(dk, JSON.parse(dec.decode(await decifrar(dk, a.dados))));
}

export function apagarCofre() {
  localStorage.removeItem(CHAVE);
}

// ---------- Kit de recuperação pela "frase da memória" ----------

// Deixa igual o que foi digitado e o que foi falado: sem acento, sem pontuação, minúsculo.
export function normalizarMemoria(t: string): string {
  return t
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, ' ')
    .split(/\s+/)
    .filter(Boolean)
    .join(' ');
}

export function forcaMemoria(t: string): { ok: boolean; aviso: string } {
  const n = normalizarMemoria(t);
  const palavras = n.split(' ').filter(Boolean);
  if (palavras.length < 5 || n.length < 25)
    return { ok: false, aviso: 'Use pelo menos 5 palavras. Ex.: o nome completo da sua avó + a rua onde ela morava.' };
  if (new Set(palavras).size < 4) return { ok: false, aviso: 'Evite repetir palavras.' };
  return { ok: true, aviso: 'Boa. Só você sabe isso.' };
}

export interface Kit {
  tipo: 'cofre-recuperacao';
  v: 1;
  dica: string;
  sal: string;
  n: number;
  p: number;
  emb: Embrulho;
}

export async function criarKit(frase12: string, memoria: string, dica: string, N = 1 << 16, p = 4): Promise<Kit> {
  const sal = aleatorio(16);
  const k = await scryptAsync(enc.encode(normalizarMemoria(memoria)), sal, { N, r: 8, p, dkLen: 32 });
  return { tipo: 'cofre-recuperacao', v: 1, dica, sal: base64.encode(sal), n: N, p, emb: await cifrar(k, enc.encode(frase12)) };
}

export async function abrirKit(kit: Kit, memoria: string): Promise<string> {
  const k = await scryptAsync(enc.encode(normalizarMemoria(memoria)), base64.decode(kit.sal), { N: kit.n, r: 8, p: kit.p, dkLen: 32 });
  try {
    return dec.decode(await decifrar(k, kit.emb));
  } catch {
    throw new Error('A frase da memória não confere');
  }
}

export function kitParaTexto(kit: Kit): string {
  return 'COFRE1:' + base64.encode(enc.encode(JSON.stringify(kit)));
}

export function textoParaKit(t: string): Kit {
  const s = t.trim();
  const j = s.startsWith('COFRE1:') ? dec.decode(base64.decode(s.slice(7).replace(/\s/g, ''))) : s;
  const k = JSON.parse(j);
  if (k.tipo !== 'cofre-recuperacao') throw new Error('Arquivo de recuperação inválido');
  return k;
}
