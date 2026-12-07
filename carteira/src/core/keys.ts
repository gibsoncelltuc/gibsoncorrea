// Geração e derivação das chaves (padrão BIP39/BIP32, compatível com MetaMask, Phantom, Trust, Ledger)
import { generateMnemonic, mnemonicToSeedSync, validateMnemonic } from '@scure/bip39';
import { wordlist } from '@scure/bip39/wordlists/english.js';
import { HDKey } from '@scure/bip32';
import { hmac } from '@noble/hashes/hmac.js';
import { sha512 } from '@noble/hashes/sha2.js';
import { ed25519 } from '@noble/curves/ed25519.js';
import * as btc from '@scure/btc-signer';
import { privateKeyToAccount } from 'viem/accounts';
import { bytesToHex } from 'viem';
import { base58 } from '@scure/base';

export function novaFrase(): string {
  return generateMnemonic(wordlist, 128); // 12 palavras
}

export function normalizarFrase(f: string): string {
  return f.trim().toLowerCase().replace(/[^a-z\s]/g, ' ').split(/\s+/).filter(Boolean).join(' ');
}

export function fraseValida(f: string): boolean {
  return validateMnemonic(normalizarFrase(f), wordlist);
}

export const PALAVRAS = wordlist;

export interface Chaves {
  btc: { priv: Uint8Array; pub: Uint8Array; endereco: string };
  evm: { priv: `0x${string}`; endereco: `0x${string}` };
  sol: { priv: Uint8Array; pub: Uint8Array; endereco: string };
}

// SLIP-0010 para ed25519 (caminho do Phantom: m/44'/501'/0'/0')
function slip10Ed25519(seed: Uint8Array, caminho: number[]): Uint8Array {
  const enc = new TextEncoder();
  let I = hmac(sha512, enc.encode('ed25519 seed'), seed);
  let k = I.slice(0, 32);
  let c = I.slice(32);
  for (const idx of caminho) {
    const i = (idx | 0x80000000) >>> 0;
    const data = new Uint8Array(37);
    data[0] = 0;
    data.set(k, 1);
    data[33] = (i >>> 24) & 0xff;
    data[34] = (i >>> 16) & 0xff;
    data[35] = (i >>> 8) & 0xff;
    data[36] = i & 0xff;
    I = hmac(sha512, c, data);
    k = I.slice(0, 32);
    c = I.slice(32);
  }
  return k;
}

export function derivarChaves(frase: string): Chaves {
  const seed = mnemonicToSeedSync(normalizarFrase(frase));
  const raiz = HDKey.fromMasterSeed(seed);

  // Bitcoin nativo SegWit (bc1q...) m/84'/0'/0'/0/0
  const b = raiz.derive("m/84'/0'/0'/0/0");
  const bPub = b.publicKey!;
  const bEnd = btc.p2wpkh(bPub).address!;

  // Ethereum e redes compatíveis (BNB, Polygon, Base) m/44'/60'/0'/0/0
  const e = raiz.derive("m/44'/60'/0'/0/0");
  const ePriv = bytesToHex(e.privateKey!) as `0x${string}`;
  const eConta = privateKeyToAccount(ePriv);

  // Solana m/44'/501'/0'/0'
  const sPriv = slip10Ed25519(seed, [44, 501, 0, 0]);
  const sPub = ed25519.getPublicKey(sPriv);

  return {
    btc: { priv: b.privateKey!, pub: bPub, endereco: bEnd },
    evm: { priv: ePriv, endereco: eConta.address },
    sol: { priv: sPriv, pub: sPub, endereco: base58.encode(sPub) },
  };
}
