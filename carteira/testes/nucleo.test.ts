const mem: Record<string,string> = {};
(globalThis as any).localStorage = { getItem:(k:string)=>mem[k]??null, setItem:(k:string,v:string)=>{mem[k]=v}, removeItem:(k:string)=>{delete mem[k]} };
const { derivarChaves, novaFrase, fraseValida } = await import('../src/core/keys.ts');
const C = await import('../src/core/cofre.ts');
const T = await import('../src/core/totp.ts');
let falhas = 0; const ok = (c:boolean, m:string) => { console.log((c?'OK  ':'FALHA ')+m); if(!c) falhas++; };
const f = 'abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon abandon about';
const k = derivarChaves(f);
ok(k.btc.endereco==='bc1qcr8te4kr609gcawutmrza0j4xv80jy8z306fyu', 'BTC '+k.btc.endereco);
ok(k.evm.endereco==='0x9858EfFD232B4033E47d90003D41EC34EcaEda94', 'EVM '+k.evm.endereco);
ok(k.sol.endereco==='HAgk14JpMQLgt6rVgv7cBQFJWFto5Dqxi472uT3DKpqk', 'SOL '+k.sol.endereco);
const nf = novaFrase(); ok(nf.split(' ').length===12 && fraseValida(nf), 'frase nova 12 palavras válida');
ok(!fraseValida(f.replace('about','abandon')), 'frase com checksum errado rejeitada');
const s = await C.criarCofre('minhaSenha123', { frase: nf, nome: 'Gibson' }, 1<<12);
const raw = localStorage.getItem('cofre_v1')!; ok(!raw.includes(nf.split(' ')[0]+' '), 'frase não aparece em texto puro');
const s2 = await C.abrirComSenha('minhaSenha123'); ok(s2.dados.frase===nf, 'abre com senha certa');
let err=''; try { await C.abrirComSenha('errada'); } catch(e:any){ err=e.message } ok(err==='Senha errada', 'senha errada recusada');
await s2.salvar({ totp: 'ABC' }); ok((await C.abrirComSenha('minhaSenha123')).dados.totp==='ABC', 'salvar dados');
const seg = new Uint8Array(32).fill(7); await s2.ligarBiometria('cred', new Uint8Array(32).fill(1), seg);
ok((await C.abrirComBiometria(seg)).dados.frase===nf, 'abre com segredo da biometria');
err=''; try { await C.abrirComBiometria(new Uint8Array(32).fill(8)); } catch(e:any){ err='x' } ok(err==='x', 'segredo bio errado recusado');
await s2.trocarSenha('novaSenha999'); ok((await C.abrirComSenha('novaSenha999')).dados.frase===nf, 'trocar senha');
const kit = await C.criarKit(nf, 'Maria José da Conceição, Rua das Flores 12', 'avó', 1<<12, 1);
const txt = C.kitParaTexto(kit); const kit2 = C.textoParaKit(txt);
ok(await C.abrirKit(kit2, 'maria jose da conceicao rua das flores 12') === nf, 'kit abre com frase falada (sem acento/pontuação)');
err=''; try { await C.abrirKit(kit2, 'maria jose da conceicao'); } catch(e:any){ err=e.message } ok(err.includes('não confere'), 'kit recusa frase incompleta');
ok(!C.forcaMemoria('Maria').ok && C.forcaMemoria('Maria José da Conceição Rua das Flores').ok, 'medidor de força');
// RFC 6238 vetor: segredo "12345678901234567890" base32, tempo 59s -> 287082 (6 dígitos)
ok(T.codigo('GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ', 59000)==='287082', 'TOTP vetor RFC 6238');
const sg = T.novoSegredo(); ok(T.confere(sg, T.codigo(sg)), 'TOTP confere');
const P = await import('../src/core/pix.ts');
const ex = '00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano de Tal6008BRASILIA62070503***63041D3D';
const c = P.lerPix(ex);
ok(c.crcOk && c.chave==='123e4567-e12b-12d1-a456-426655440000' && c.nome==='Fulano de Tal' && c.cidade==='BRASILIA', 'Pix: lê o exemplo oficial do Banco Central (CRC confere)');
ok(!P.lerPix(ex.slice(0,-1)+'E').crcOk, 'Pix: detecta QR adulterado');
const g = P.gerarPix({ chave: 'gibson@exemplo.com', nome: 'Gibson Corrêa', cidade: 'São Paulo', valor: 12.5, txid: 'VORTYX1' });
const lg = P.lerPix(g);
ok(lg.crcOk && lg.valor===12.5 && lg.chave==='gibson@exemplo.com' && lg.nome==='GIBSON CORREA' && lg.txid==='VORTYX1', 'Pix: gera cobrança válida e relê');
ok(P.categoria('5541','AUTO POSTO X')==='Combustível' && P.categoria('0000','DROGASIL 123')==='Saúde' && P.categoria('5411','ATACADAO')==='Mercado', 'Pix: categorias');
const A = await import('../src/core/arbitragem.ts');
const tx0 = { binance: 0.1, foxbit: 0.5, mercadobitcoin: 0.7, okx: 0.1, jupiter: 0 };
const caro = A.calcular([{ fonte:'foxbit', par:'BTC/BRL', compra:300000, venda:299900 }, { fonte:'binance', par:'BTC/BRL', compra:306100, venda:306000 }], 10000, tx0);
const conta = 10000*0.995/300000; const esperado = (conta-0.0001)*306000*0.999 - 10000;
ok(caro.length===1 && caro[0].compraEm==='foxbit' && caro[0].vendeEm==='binance' && Math.abs(caro[0].lucro-esperado)<0.01 && caro[0].lucro>0, 'Arbitragem: 2% de diferença dá lucro certo ('+caro[0].lucro.toFixed(2)+')');
const fino = A.calcular([{ fonte:'foxbit', par:'BTC/BRL', compra:300000, venda:299990 }, { fonte:'binance', par:'BTC/BRL', compra:300400, venda:300300 }], 10000, tx0);
ok(fino[0].lucro<0 && fino[0].brutoPct>0, 'Arbitragem: 0,1% de diferença vira prejuízo depois das taxas ('+fino[0].lucro.toFixed(2)+')');
const PV = await import('../src/core/privacidade.ts');
ok(PV.checarLink('jup.ag').nivel==='ok' && PV.checarLink('https://app.raydium.io/swap').nivel==='ok', 'Navegador: sites verdadeiros passam');
ok(PV.checarLink('jup-ag.com').nivel==='perigo' && PV.checarLink('raydiurn.io').nivel==='perigo' && PV.checarLink('phantom-wallet.app').nivel==='perigo', 'Navegador: imitações são bloqueadas');
ok(PV.checarLink('http://binance.com').nivel==='perigo' && PV.checarLink('xn--jp-ag.com').nivel==='perigo' && PV.checarLink('solana-airdrop-claim.io').nivel==='perigo', 'Navegador: http, punycode e airdrop falso bloqueados');
ok(PV.checarLink('meusite-qualquer.com.br').nivel==='atencao', 'Navegador: site desconhecido pede cuidado');
const V = await import('../src/core/cacador.ts');
const base = { mint:'X', simbolo:'X', nome:'X', url:'', dex:'raydium', preco:0.01, liquidez:150000, mcap:2e6, idadeH:72, fontes:['dexscreener'] };
const bom = V.analisar({ ...base, vol:{m5:20000,h1:200000,h6:900000,h24:2e6}, muda:{m5:2,h1:6,h6:15,h24:40}, tx:{m5:[60,30],h1:[700,400],h6:[3000,2000],h24:[9000,7000]} } as any, { nota:90, perigos:[], avisos:[], lpTravada:100, ok:true });
ok(bom.sinal==='ENTRAR' && !!bom.plano && bom.plano.stop < bom.plano.entrada && bom.plano.alvo1 > bom.plano.entrada, 'Vyx: moeda saudável vira ENTRAR com stop e alvo ('+bom.nota+')');
const esticada = V.analisar({ ...base, vol:{m5:90000,h1:600000,h6:900000,h24:2e6}, muda:{m5:25,h1:80,h6:120,h24:300}, tx:{m5:[200,50],h1:[900,300],h6:[3000,2000],h24:[9000,7000]} } as any, { nota:90, perigos:[], avisos:[], lpTravada:100, ok:true });
ok(esticada.sinal!=='ENTRAR', 'Vyx: moeda que já explodiu não recebe ENTRAR ('+esticada.sinal+')');
const rug = V.analisar({ ...base, vol:{m5:20000,h1:200000,h6:900000,h24:2e6}, muda:{m5:2,h1:6,h6:15,h24:40}, tx:{m5:[60,30],h1:[700,400],h6:[3000,2000],h24:[9000,7000]} } as any, { nota:10, perigos:['Dono pode criar mais moedas'], avisos:[], lpTravada:0, ok:false });
ok(rug.sinal!=='ENTRAR', 'Vyx: moeda com perigo de golpe nunca vira ENTRAR');
const ES = await import('../src/core/estrategias.ts');
{ // backtest: em tendência de alta firme, seguir tendência ganha; taxa nunca deixa operação parada lucrar
  const vs:any[] = []; let px = 100; for (let i=0;i<1500;i++){ const o=px; px*=1.0015+Math.sin(i/7)*0.004; vs.push({t:i*300000,o,h:Math.max(o,px)*1.002,l:Math.min(o,px)*0.998,c:px,v:1000+(i%10)*50}); }
  const r = ES.backtest(vs, { est:'tendencia', a:9, b:21, sl:2, tp:0, trail:2, hold:144, lado:'compra', risco:0.01 } as any, 1000, ES.CUSTOS.cripto);
  ok(r.retorno>0 && !r.quebrou && r.ops>0, 'Backtest: tendência de alta firme dá lucro ('+(r.retorno*100).toFixed(1)+'%, '+r.ops+' ops)');
  const lat:any[] = []; for (let i=0;i<1500;i++){ const c=100+((i*7919)%13-6)*0.05; lat.push({t:i*300000,o:100,h:Math.max(100,c)+0.05,l:Math.min(100,c)-0.05,c,v:1000}); }
  const r2 = ES.backtest(lat, { est:'scalp_rsi', a:3, b:25, sl:1, tp:1.5, trail:0, hold:12, lado:'ambos', risco:0.01 } as any, 1000, ES.CUSTOS.memecoin);
  ok(r2.retorno<0.05, 'Backtest: scalp em mercado de lado com taxa de memecoin não vira máquina de dinheiro ('+(r2.retorno*100).toFixed(1)+'%)');
  const a = ES.agregar(vs.slice(0,12), 3); ok(a.length===4 && a[0].o===vs[0].o && a[0].c===vs[2].c && a[0].v===vs[0].v+vs[1].v+vs[2].v, 'Backtest: agregar velas de 5 em 15 min');
}
const CM = await import('../src/core/comunidade.ts');
{ const kk = CM.chaveNostr(new Uint8Array(32).fill(9)); const e = CM.assinar(kk.priv, 1, 'teste #vortyx', [['t','vortyx']]);
  ok(e.pubkey.length===64 && e.sig.length===128 && CM.confere(e), 'Comunidade: post assinado e verificado (Nostr)');
  ok(!CM.confere({ ...e, content: 'alterado' }), 'Comunidade: post alterado é recusado'); }
const LA = await import('../src/core/lancamento.ts');
{ const c0 = LA.curvaInicial(); const p0 = LA.precoCurva(c0); const q = LA.comprar(c0, 1); ok(q>0 && LA.precoCurva(c0) > p0, 'Lançamento: comprar na curva sobe o preço');
  const sim = LA.simular({ devSol: 0.5, interesse: 0.3, rodadas: 60, solUsd: 150, passos: 300 }); ok(sim.formou >= 0 && sim.formou <= 1 && sim.rodadas===60, 'Lançamento: simulação roda ('+Math.round(sim.formou*100)+'% formaram)'); }
console.log(falhas? `${falhas} FALHA(S)` : 'TUDO OK'); process.exit(falhas?1:0);
