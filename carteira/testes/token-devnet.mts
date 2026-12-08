// Cria um token DE VERDADE e trabalha com ele: distribui, queima, cria mais e trava a quantidade.
// Padrão: roda na máquina oficial da Solana local (LiteSVM, com o programa Token-2022 de verdade).
// Com REDE=devnet FRASE="..." roda na rede de testes pública (precisa de SOL do faucet.solana.com).
(globalThis as any).localStorage = { _: {} as any, getItem(k: string) { return this._[k] ?? null; }, setItem(k: string, v: string) { this._[k] = v; } };
const T = await import('../src/core/token.ts');
const { Transaction, PublicKey } = await import('@solana/web3.js');
const { unpackAccount, TOKEN_2022_PROGRAM_ID } = await import('@solana/spl-token');
if (process.env.REDE !== 'devnet') {
  const { LiteSVM } = await import('litesvm');
  const svm = new LiteSVM();
  const conta = (pk: any) => { const a = svm.getAccount(pk); return a ? { data: Buffer.from(a.data), owner: a.owner, lamports: Number(a.lamports), executable: a.executable, rentEpoch: 0 } : null; };
  const falsa: any = {
    getLatestBlockhash: async () => ({ blockhash: svm.latestBlockhash(), lastValidBlockHeight: 1e9 }),
    getMinimumBalanceForRentExemption: async (n: number) => Number(svm.minimumBalanceForRentExemption(BigInt(n))),
    getAccountInfo: async (pk: any) => conta(pk),
    getBalance: async (pk: any) => Number(svm.getBalance(pk) ?? 0n),
    getTokenAccountBalance: async (pk: any) => { const a = conta(pk); if (!a) throw new Error('sem conta'); const u = unpackAccount(pk, a as any, TOKEN_2022_PROGRAM_ID); return { value: { uiAmount: Number(u.amount) / 1e6 } }; },
    sendRawTransaction: async (buf: Buffer) => { const r: any = svm.sendTransaction(Transaction.from(buf)); if (typeof r.err === 'function') throw new Error('rede recusou: ' + r.meta().logs().slice(-2).join(' | ')); svm.expireBlockhash(); return 'local-' + Math.random().toString(36).slice(2); },
    confirmTransaction: async () => ({ value: { err: null } }),
    requestAirdrop: async (pk: any, l: number) => { svm.airdrop(pk, BigInt(l)); return 'airdrop'; },
  };
  T.usarConexao('devnet', falsa);
  console.log('rodando na máquina Solana local (LiteSVM, Token-2022 oficial)');
}
void PublicKey;
const { derivarChaves, novaFrase } = await import('../src/core/keys.ts');
let falhas = 0; const ok = (c: boolean, m: string) => { console.log((c ? 'OK  ' : 'FALHA ') + m); if (!c) falhas++; };
const k = derivarChaves(process.env.FRASE || novaFrase());
console.log('carteira de teste', k.sol.endereco);
if ((await T.saldoSolRede(k.sol.endereco, 'devnet')) < 0.05) {
  try { await T.conexao('devnet').requestAirdrop(new (await import('@solana/web3.js')).PublicKey(k.sol.endereco), 1e9); } catch (e) { console.log('faucet:', (e as Error).message.slice(0, 160)); }
}
const saldo = await T.saldoSolRede(k.sol.endereco, 'devnet');
ok(saldo >= 0.05, 'SOL de teste na carteira: ' + saldo);
if (saldo < 0.05) { console.log('sem SOL de teste: rode de novo com FRASE=<frase> depois de carregar no faucet.solana.com'); process.exit(1); }
const novo = { nome: 'Gibson Coin Teste', simbolo: 'GIBT', descricao: 'Token de teste do Vortyx', imagem: 'https://gibsoncelltuc.github.io/gibsoncorrea/icone-512.png', decimais: 6, quantidade: 1_000_000_000, taxaBps: 100, travarQuantidade: false };
console.log('custo estimado', (await T.custoEstimado(novo, 'devnet')).toFixed(5), 'SOL');
const c = await T.criarToken(novo, k.sol.priv, 'devnet');
console.log('token', c.mint, T.explorador('token', c.mint, 'devnet'));
const i = await T.info(c.mint, 'devnet');
ok(i.nome === 'Gibson Coin Teste' && i.simbolo === 'GIBT' && i.emCirculacao === 1e9 && i.podeCriarMais && !i.podeCongelar && i.extra.some(([a]) => a === 'descricao'), `token criado e lido da rede: ${i.nome} (${i.simbolo}) · ${i.emCirculacao} em circulação · sem poder de congelar`);
ok((await T.meuSaldo(c.mint, k.sol.endereco, 'devnet')) === 1e9, 'saldo do criador = 1 bilhão');
const amigos = [derivarChaves(novaFrase()).sol.endereco, derivarChaves(novaFrase()).sol.endereco];
await T.distribuir(c.mint, 6, amigos.map((para) => ({ para, qtd: 1000 })), k.sol.priv, 'devnet');
ok((await T.meuSaldo(c.mint, amigos[0], 'devnet')) === 990 && (await T.meuSaldo(c.mint, amigos[1], 'devnet')) === 990, 'distribuiu 1.000 para 2 carteiras (cada uma recebeu 990: 1% de taxa automática retida)');
const antes = await T.meuSaldo(c.mint, k.sol.endereco, 'devnet');
await T.coletarTaxas(c.mint, k.sol.priv, 'devnet');
ok((await T.meuSaldo(c.mint, k.sol.endereco, 'devnet')) - antes === 20, 'dono coletou as taxas retidas (+20 = 1% de 2.000)');
await T.queimar(c.mint, 6, 1000, k.sol.priv, 'devnet');
ok((await T.info(c.mint, 'devnet')).emCirculacao === 1e9 - 1000, 'queimou 1.000 (saiu de circulação)');
await T.criarMais(c.mint, 6, 500, k.sol.priv, 'devnet');
ok((await T.info(c.mint, 'devnet')).emCirculacao === 1e9 - 500, 'criou mais 500 (antes de travar)');
await T.travarQuantidade(c.mint, k.sol.priv, 'devnet');
ok(!(await T.info(c.mint, 'devnet')).podeCriarMais, 'quantidade travada para sempre (ninguém cria mais)');
let barrou = false; try { await T.criarMais(c.mint, 6, 1, k.sol.priv, 'devnet'); } catch { barrou = true; }
ok(barrou, 'depois de travar, a rede recusa criar mais');
console.log(falhas ? `${falhas} FALHA(S)` : 'TUDO OK'); process.exit(falhas ? 1 : 0);
