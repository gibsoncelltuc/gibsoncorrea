// Testes do funil de decisão, temperatura, taxas, robô do Telegram e campanha. Uso: npx tsx testes/funil-robo.mts
import assert from 'node:assert/strict';
import { ESTILOS, aplicarNegocio, decidir, fluxo, custoIdaVolta, deveSair, tokensCompra, type Moeda } from '../src/core/scalp';
import { RoboTg, corpoMensagem } from '../src/core/robotg';
import { campanha, perfis, vencidos, quando, canalTg, discordPostar, telegramPostar, MARCA_PADRAO } from '../src/core/divulgacao';
import { validarTaxas, contaDeTaxa, cobravel, renda, WSOL } from '../src/core/taxas';

let n = 0; const ok = (nome: string) => { n++; console.log('ok', nome); };
const T = 1_800_000_000_000;
const nova = (): Moeda => ({ mint: 'M1', nome: 'Teste', simbolo: 'TST', nasceu: T, criador: 'dev', dex: '', liqUsd: 0, preco: 0, mcapSol: 0, picoMcapSol: 0, amostras: [], negocios: [], carteiras: {}, devPct: null, devVendeu: false, blocoInicial: 0, topo10: null, checagens: [], nota: 80, estado: 'aprovada', fonte: 'pump.fun ao vivo', analisada: T, rugEm: 0, vistaDex: false });
// curva da pump.fun: k constante; compra de x SOL move as reservas
let vS = 30, vT = 1_073_000_000;
const neg = (m: Moeda, t: number, quem: string, compra: boolean, sol: number) => { const k = vS * vT; if (compra) { vS += sol; } else { vS -= sol; } const antes = vT; vT = k / vS; aplicarNegocio(m, t, quem, compra, sol, Math.abs(antes - vT), vS, vT, 60); };
const est = (id: string) => ESTILOS.find((e) => e.id === id)!;
const recuo = est('recuo'), cedo = est('cedo'), momento = est('momento');

{ // cedo: 8 compradores nos primeiros segundos passa por todas as etapas
  vS = 30; vT = 1_073_000_000; const m = nova();
  for (let i = 0; i < 9; i++) neg(m, T + 1000 + i * 500, 'c' + i, true, 0.3);
  const d = decidir(m, cedo, 60, T + 6000);
  assert.equal(d.ok, true, d.motivo); ok('funil aprova nascimento com 9 compradores: ' + d.motivo);
  assert.equal(decidir(m, cedo, 60, T + 40000).etapa, 'dados'); ok('etapa dados barra preço parado há mais de 20 s');
  m.estado = 'reprovada'; assert.equal(decidir(m, cedo, 60, T + 6000).etapa, 'projeto'); m.estado = 'aprovada'; ok('analista tem poder de veto');
  m.nota = 40; assert.equal(decidir(m, cedo, 60, T + 6000).etapa, 'projeto'); m.nota = 80;
  assert.equal(decidir(m, cedo, 60, T + 6000, 0.005).etapa, 'custo'); ok('etapa custo barra tamanho pequeno demais (taxa fixa come o lucro): ' + (custoIdaVolta(m, 0.005, 60) * 100).toFixed(1) + '%');
  assert.ok(custoIdaVolta(m, 0.1, 60) > 0.03 && custoIdaVolta(m, 0.1, 60) < 0.07); ok('custo de ida e volta de 0,1 SOL: ' + (custoIdaVolta(m, 0.1, 60) * 100).toFixed(1) + '%');
  neg(m, T + 6500, 'dev', false, 0.2); assert.equal(m.devVendeu, true); assert.equal(decidir(m, cedo, 60, T + 7000).motivo, 'criador vendeu'); ok('criador vendeu: veto e saída');
  const p = { mint: 'M1', simbolo: 'TST', estilo: 'cedo', t0: T + 6000, solIn: 0.1, tokens: tokensCompra(m, 0.1, 60), precoIn: m.preco, picoRes: 0, motivoIn: '' };
  assert.equal(deveSair(p, m, cedo, 60, T + 7000), 'criador vendeu');
}
{ // recuo: sobe 40%, cai 22% do topo → entra; momento não entra na queda
  vS = 30; vT = 1_073_000_000; const m = nova();
  for (let i = 0; i < 12; i++) neg(m, T + 1000 + i * 1000, 'c' + i, true, 0.5); // +6 SOL: preço sobe ~44%
  assert.equal(decidir(m, recuo, 60, T + 13000).etapa, 'sinal'); ok('recuo não compra no topo');
  for (let i = 0; i < 4; i++) neg(m, T + 14000 + i * 1000, 'c' + i, false, 1);    // vende 4 SOL
  const caiu = 1 - m.preco / m.alto!;
  const d = decidir(m, recuo, 60, T + 18000);
  assert.ok(caiu > 0.2 && caiu < 0.3, 'queda ' + caiu); assert.equal(d.ok, true, d.motivo); ok('recuo compra a queda de 20-30% depois de alta: ' + d.motivo);
  assert.equal(decidir(m, momento, 60, T + 18000).ok, false);
  const fx = fluxo(m, T + 18000); assert.equal(fx.temp, 'morno'); assert.ok(fx.ofi > 0 && fx.ofi < 1); ok(`temperatura ${fx.temp}: ${fx.volSol} SOL em ${fx.negocios} negócios, pressão ${fx.ofi.toFixed(2)}`);
  for (let i = 0; i < 20; i++) neg(m, T + 19000 + i * 100, 'z' + i, true, 0.4);
  assert.equal(fluxo(m, T + 21000).temp, 'quente'); assert.equal(fluxo(m, T + 200000).temp, 'frio'); ok('classifica quente e frio pelo volume do último minuto');
  const a = m.amostras; a[a.length - 1].preco = a[a.length - 2].preco * 2; m.curvaEm = T + 21000;
  assert.equal(decidir(m, recuo, 60, T + 21000).etapa, 'integridade'); ok('etapa integridade barra salto anormal de preço');
}
{ // robô do Telegram
  vS = 30; vT = 1_073_000_000; const m = nova(); m.mint = 'So11111111111111111111111111111111111111112'; m.checagens = [{ nome: 'X/Twitter', ok: true, txt: 'perfil <ok>', peso: 10 }];
  for (let i = 0; i < 30; i++) neg(m, T + i * 1000, 'c' + i, true, 0.6);
  const motor: any = { moedas: new Map([[m.mint, m]]), solUsd: 60, vigiadas: () => [m], placar: () => [{ nome: 'Recuo rápido', ops: 4, ganhos: 2, lucroSol: 0.012, real: false }] };
  const r = new RoboTg(motor, { site: 'https://app/', bps: 50, usuario: 'vortyx_bot', canal: '@canal', agora: () => T + 31000 });
  const msg = (text: string, id = 7) => r.responder({ message: { chat: { id }, from: { id }, text } });
  assert.match(msg('/start')[0].texto, /nunca guardo seu dinheiro/); assert.match(msg('/quentes')[0].texto, /🔥.*\$TST/s); assert.match(msg('/novas')[0].texto, /\$TST/);
  const a = msg('/analisar ' + m.mint)[0]; assert.match(a.texto, /80\/100/); assert.match(a.texto, /perfil &lt;ok&gt;/); assert.equal(a.botoes![0].url, `https://app/?t=${m.mint}&ref=7`); ok('robô: /analisar mostra a ficha, escapa HTML e manda comprar pelo app com o link de indicação');
  assert.match(msg('/comprar ' + m.mint)[0].texto, /0,5% por troca/); assert.match(msg('/placar')[0].texto, /50% de acerto/); assert.match(msg(m.mint)[0].texto, /80\/100/); assert.match(msg('oi')[0].texto, /ajuda/);
  r.responder({ message: { chat: { id: 9 }, from: { id: 9 }, text: '/start ref_7' } }); r.responder({ message: { chat: { id: 9 }, from: { id: 9 }, text: '/start ref_7' } });
  assert.match(msg('/convidar')[0].texto, /start=ref_7[\s\S]*: 1$/); ok('robô: convite conta uma vez por pessoa');
  const an = r.anuncio(m)!; assert.equal(an.chat, '@canal'); assert.equal(r.anuncio(m), null); ok('robô: alerta do canal sai uma vez por moeda');
  const c: any = corpoMensagem(an); assert.equal(c.parse_mode, 'HTML'); assert.equal(c.reply_markup.inline_keyboard.length, 2);
}
{ // campanha e conexões
  const marca = { ...MARCA_PADRAO, robo: '@vortyx_bot' };
  const posts = campanha(marca);
  assert.ok(posts.length >= 15); for (const p of posts) { assert.ok(p.curto.length <= 280, `${p.id} curto ${p.curto.length}`); assert.ok(!/lucro garantido|fique rico|sem risco/i.test(p.curto + p.longo)); }
  assert.equal(new Set(posts.map((p) => p.id)).size, posts.length); ok(`campanha: ${posts.length} posts, todos cabem no X e nenhum promete lucro`);
  for (const p of perfis(marca)) assert.ok(p.bio.length <= p.limite, `${p.rede} bio ${p.bio.length}/${p.limite}`); ok('perfis: todas as bios cabem no limite de cada rede');
  const l1 = posts.find((p) => p.id === 'l1')!, t = quando(l1, '2026-12-20');
  assert.equal(t, Date.UTC(2026, 11, 20, 12)); // 9h de Brasília
  assert.deepEqual(vencidos(posts, { lancamento: '2026-12-20', feitos: {} }, 'telegram', t + 60000).map((p) => p.id), ['l1']);
  assert.deepEqual(vencidos(posts, { lancamento: '2026-12-20', feitos: { l1: { telegram: 1 } } }, 'telegram', t + 60000), []);
  assert.deepEqual(vencidos(posts, { lancamento: '2026-12-20', feitos: { l1: { telegram: 1 } } }, 'discord', t + 60000).map((p) => p.id), ['l1']);
  assert.deepEqual(vencidos(posts, { lancamento: '', feitos: {} }, 'telegram', t), []); ok('agenda: posta na hora, uma vez por rede, sem despejar atrasados');
  assert.equal(canalTg('https://t.me/meucanal'), '@meucanal'); assert.equal(canalTg('-100123'), '-100123');
  const visto: any[] = []; const f: any = async (u: string, o: any) => { visto.push([u, JSON.parse(o.body)]); return { ok: true, status: 204, json: async () => ({ ok: true, result: { message_id: 5 } }) }; };
  assert.equal((await telegramPostar('1:a', '@c', 'oi', f)).message_id, 5); assert.equal(visto[0][0], 'https://api.telegram.org/bot1:a/sendMessage'); assert.equal(visto[0][1].chat_id, '@c');
  await discordPostar('https://discord.com/api/webhooks/1/x', 'oi', f); await assert.rejects(discordPostar('https://evil.com/x', 'oi', f)); ok('conexões: Telegram e Discord montam a chamada certa e recusam webhook falso');
}
{ // taxa de operação
  assert.equal(validarTaxas({ carteira: '', bps: 50, site: '' }), null); assert.equal(validarTaxas({ carteira: 'xx', bps: 50, site: '' }), null);
  const v = validarTaxas({ carteira: '11111111111111111111111111111112', bps: 500, site: '' })!; assert.equal(v.bps, 100);
  assert.equal(contaDeTaxa(v.carteira).length >= 32, true); assert.equal(cobravel(WSOL, 'x'), true); assert.equal(cobravel('a', 'b'), false);
  assert.equal(renda(10000, 50).dia, 50); assert.equal(renda(10000, 50).mes, 1500); ok('taxa: nunca passa de 1%, só em troca com SOL, US$ 10 mil/dia a 0,5% = US$ 50/dia');
}
console.log(`\nTUDO OK (${n} verificações)`);
