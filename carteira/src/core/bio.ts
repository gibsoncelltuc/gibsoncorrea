// Entrada por rosto/digital usando passkey com extensão PRF.
// O PRF devolve um segredo que só sai do chip seguro depois da biometria; com ele abrimos o cofre.
import { base64url } from '@scure/base';

const b = (u: Uint8Array) => u as unknown as BufferSource;

export async function biometriaDisponivel(): Promise<boolean> {
  try {
    return !!window.PublicKeyCredential && (await PublicKeyCredential.isUserVerifyingPlatformAuthenticatorAvailable());
  } catch {
    return false;
  }
}

function rand(n: number) {
  const u = new Uint8Array(n);
  crypto.getRandomValues(u);
  return u;
}

// Cria a passkey e já tenta obter o segredo PRF. Retorna null se o aparelho não suporta PRF.
export async function registrarBiometria(nome: string): Promise<{ cred: string; sal: Uint8Array; segredo: Uint8Array } | null> {
  const sal = rand(32);
  const cred = (await navigator.credentials.create({
    publicKey: {
      challenge: b(rand(32)),
      rp: { name: 'Vortyx' },
      user: { id: b(rand(16)), name: nome || 'cofre', displayName: nome || 'Vortyx' },
      pubKeyCredParams: [{ type: 'public-key', alg: -7 }, { type: 'public-key', alg: -257 }],
      authenticatorSelection: { authenticatorAttachment: 'platform', userVerification: 'required', residentKey: 'preferred' },
      timeout: 60000,
      extensions: { prf: { eval: { first: b(sal) } } } as AuthenticationExtensionsClientInputs,
    },
  })) as PublicKeyCredential | null;
  if (!cred) return null;
  const ext = cred.getClientExtensionResults() as { prf?: { enabled?: boolean; results?: { first?: ArrayBuffer } } };
  if (!ext.prf?.enabled && !ext.prf?.results) return null;
  const id = base64url.encode(new Uint8Array(cred.rawId));
  let segredo: Uint8Array | null = ext.prf?.results?.first ? new Uint8Array(ext.prf.results.first) : null;
  if (!segredo) segredo = await lerSegredo(id, sal);
  if (!segredo) return null;
  return { cred: id, sal, segredo };
}

export async function lerSegredo(cred: string, sal: Uint8Array): Promise<Uint8Array | null> {
  const r = (await navigator.credentials.get({
    publicKey: {
      challenge: b(rand(32)),
      allowCredentials: [{ type: 'public-key', id: b(base64url.decode(cred)) }],
      userVerification: 'required',
      timeout: 60000,
      extensions: { prf: { eval: { first: b(sal) } } } as AuthenticationExtensionsClientInputs,
    },
  })) as PublicKeyCredential | null;
  if (!r) return null;
  const ext = r.getClientExtensionResults() as { prf?: { results?: { first?: ArrayBuffer } } };
  return ext.prf?.results?.first ? new Uint8Array(ext.prf.results.first) : null;
}
