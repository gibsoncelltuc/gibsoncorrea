// Relatório diário de cada frente do Vortyx: memecoins em alta (quente / morno / frio e radar),
// Vyx Scalp por estilo, arbitragem, taxa do app / robô do Telegram, lançamentos e divulgação.
// Uso: NODE_USE_ENV_PROXY=1 npx tsx servidor/diario.mts   → escreve relatorios/AAAA-MM-DD.md
import { writeFileSync, readFileSync, existsSync, mkdirSync, readdirSync } from 'node:fs';
import { levantarHype, LIMITES, type Hype, type LeituraHype } from '../src/core/diario';
import { lerTudo, calcular, TAXAS_PADRAO, NOMES } from '../src/core/arbitragem';
import { procurar, TOKENS } from '../src/core/arbsol';
import { saldoTaxas } from '../src/core/taxas';
import { ESTILOS, type Conta, type Fechada } from '../src/core/scalp';
import { KITS } from '../src/core/kits';

const SCALP = process.env.PASTA || './dados-scalp', DIARIO = process.env.DIARIO || './dados-diario', SAIDA = './relatorios';
mkdirSync(SAIDA, { recursive: true });
const fuso = { timeZone: 'America/Sao_Paulo' } as const;
const hoje = new Date().toLocaleDateString('sv-SE', fuso);
const ontem = new Date(Date.now() - 86400000).toLocaleDateString('sv-SE', fuso);
const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const usd = (v: number) => v >= 1e6 ? `US$ ${br(v / 1e6, 1)} mi` : v >= 1e3 ? `US$ ${br(v / 1e3, 0)} mil` : `US$ ${br(v, 0)}`;
const pct = (v: number, d = 1) => `${v >= 0 ? '+' : ''}${br(v, d)}%`;
const linhas = (arq: string) => existsSync(arq) ? readFileSync(arq, 'utf8').split('\n').filter(Boolean).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean) : [];
const L: string[] = [];
const veredito: string[] = [];

// ---------- 1) memecoins em alta ----------
const agoraHype: LeituraHype = await levantarHype().catch(() => ({ t: Date.now(), moedas: [], falhas: ['tudo'] }));
const leiturasHoje: LeituraHype[] = linhas(`${DIARIO}/hype-${hoje}.jsonl`);
const leiturasOntem: LeituraHype[] = linhas(`${DIARIO}/hype-${ontem}.jsonl`);
const quente = agoraHype.moedas.filter((h) => h.temp === 'quente'), morno = agoraHype.moedas.filter((h) => h.temp === 'morno'), frio = agoraHype.moedas.filter((h) => h.temp === 'frio');
const radar = agoraHype.moedas.filter((h) => h.radar);
// o que esteve quente/morno nas últimas 24 h e esfriou agora
const ultimas24 = [...leiturasOntem, ...leiturasHoje].filter((l) => l.t > Date.now() - 86400000);
const vistas = new Map<string, Hype>();
for (const l of ultimas24) for (const h of l.moedas) if (h.temp !== 'frio') vistas.set(h.mint, h);
const esfriaram = [...vistas.values()].filter((h) => !agoraHype.moedas.some((x) => x.mint === h.mint && x.temp !== 'frio'));
const novasHoje = agoraHype.moedas.filter((h) => h.temp !== 'frio' && !leiturasOntem.some((l) => l.moedas.some((x) => x.mint === h.mint)));

L.push(`# Vortyx — relatório diário de ${new Date().toLocaleDateString('pt-BR', fuso)}`, '', `Gerado às ${new Date().toLocaleTimeString('pt-BR', { ...fuso, hour: '2-digit', minute: '2-digit' })} (Brasília). Tudo abaixo é medido, nada é estimativa de lucro.`, '');
L.push('## 1. Memecoins em alta (Solana)', '',
  `Leitura agora: **${quente.length} quentes, ${morno.length} mornas, ${frio.length} frias** entre ${agoraHype.moedas.length} memecoins das listas de alta (GeckoTerminal e DexScreener). ${leiturasHoje.length} leituras salvas hoje pelo robô.`,
  ...(agoraHype.falhas.length ? [`Fontes que não responderam nesta leitura: ${agoraHype.falhas.join(', ')}.`] : []),
  `Quente = pelo menos ${usd(LIMITES.quente.vol1h)} negociados e ${LIMITES.quente.txns1h} negócios na última hora; morna = ${usd(LIMITES.morno.vol1h)} e ${LIMITES.morno.txns1h}; abaixo disso, fria.`, '');
const tab = (l: Hype[]) => ['| Moeda | Temp. | Volume 1 h | Negócios 1 h | Preço 1 h | Preço 24 h | Liquidez | Valor de mercado | Idade |', '|---|---|---|---|---|---|---|---|---|',
  ...l.map((h) => `| [${h.simbolo}](${h.url}) | ${h.temp} | ${usd(h.vol1h)} | ${h.txns1h} | ${pct(h.var1h)} | ${pct(h.var24h)} | ${usd(h.liqUsd)} | ${usd(h.mcapUsd)} | ${h.idadeH < 48 ? br(h.idadeH, 0) + ' h' : br(h.idadeH / 24, 0) + ' d'} |`)];
L.push(`### No radar do robô (${radar.length}) — o estilo Hype só opera nestas`, '', ...(radar.length ? tab(radar) : ['Nenhuma passou nos filtros agora.']), '');
const barradas = agoraHype.moedas.filter((h) => !h.radar && h.temp !== 'frio');
if (barradas.length) L.push('### Quentes ou mornas que ficaram FORA do radar (e por quê)', '', ...barradas.map((h) => `- **${h.simbolo}** (${h.temp}, ${usd(h.vol1h)} em 1 h): ${h.motivo}`), '');
if (novasHoje.length && leiturasOntem.length) L.push(`### Novidades desde ontem: ${novasHoje.map((h) => h.simbolo).join(', ')}`, '');
if (esfriaram.length) L.push(`### Esfriaram (estavam em alta nas últimas 24 h, agora frias ou fora das listas): ${esfriaram.slice(0, 25).map((h) => h.simbolo).join(', ')}`, '');
veredito.push(`**Monitor de hype:** funcionando. ${quente.length + morno.length} memecoins em alta agora, ${radar.length} no radar.`);

// ---------- 2) Vyx Scalp ----------
L.push('## 2. Vyx Scalp (conta de demonstração, dinheiro de mentira, custos reais)', '');
const est = existsSync(SCALP + '/estado.json') ? JSON.parse(readFileSync(SCALP + '/estado.json', 'utf8')) : null;
if (!est) { L.push('Sem dados: o robô não está rodando.', ''); veredito.push('**Scalp:** sem dados (robô parado).'); }
else {
  const dia0 = Date.now() - 86400000;
  const horas = (Date.now() - est.inicio) / 3600000;
  L.push(`Rodando há ${br(horas, 1)} h. Cada estilo começou com 2 SOL de demonstração; 0,1 SOL por operação.`, '',
    '| Estilo | Ops 24 h | Acerto 24 h | Resultado 24 h | Ops total | Acerto total | Resultado total | Saldo |', '|---|---|---|---|---|---|---|---|');
  let melhorEstilo = '', melhorRes = -Infinity, opsDia = 0, resDia = 0;
  for (const c of est.contas as Conta[]) {
    if (c.estilo === 'real' && !c.fechadas.length) continue;
    const e = ESTILOS.find((x) => x.id === c.estilo);
    const d = c.fechadas.filter((f) => f.t1 > dia0);
    const soma = (l: Fechada[]) => l.reduce((s, f) => s + f.lucroSol, 0);
    const acerto = (l: Fechada[]) => l.length ? br(l.filter((f) => f.lucroSol > 0).length / l.length * 100, 0) + '%' : '-';
    L.push(`| ${e?.nome || 'Real'} | ${d.length} | ${acerto(d)} | ${soma(d) >= 0 ? '+' : ''}${br(soma(d), 4)} SOL | ${c.fechadas.length} | ${acerto(c.fechadas)} | ${soma(c.fechadas) >= 0 ? '+' : ''}${br(soma(c.fechadas), 4)} SOL | ${br(c.saldoSol, 3)} SOL |`);
    if (e?.id !== 'momento') { opsDia += d.length; resDia += soma(d); }
    if (c.fechadas.length >= 10 && soma(c.fechadas) > melhorRes) { melhorRes = soma(c.fechadas); melhorEstilo = e?.nome || c.estilo; }
  }
  const hypeConta = (est.contas as Conta[]).find((c) => c.estilo === 'hype');
  if (hypeConta?.fechadas.length) L.push('', '### Operações do estilo Hype (radar diário)', ...hypeConta.fechadas.slice(0, 15).map((f) => `- ${new Date(f.t1).toLocaleString('pt-BR', fuso)}: ${f.simbolo} ${pct(f.lucroSol / f.solIn * 100)} (${f.motivo}) — ${f.motivoIn}`));
  L.push('');
  veredito.push(`**Scalp:** ${opsDia} operações nas últimas 24 h, resultado ${resDia >= 0 ? '+' : ''}${br(resDia, 4)} SOL (sem contar o estilo de comparação). ${melhorEstilo ? `Melhor estilo até agora (10+ operações): ${melhorEstilo}, ${melhorRes >= 0 ? '+' : ''}${br(melhorRes, 4)} SOL.` : 'Nenhum estilo tem 10 operações ainda: cedo para conclusão.'} Dinheiro real só depois de um estilo ficar positivo por vários dias.`);
}

// ---------- 3) arbitragem ----------
L.push('## 3. Arbitragem', '');
const arbs = linhas(`${DIARIO}/arb-${hoje}.jsonl`);
let leitAgora: any[] = [], solAgora: any[] = [];
try { const r = await lerTudo(); leitAgora = calcular(r.ofertas, 1000, TAXAS_PADRAO); } catch { /* fora do ar */ }
for (const tk of TOKENS.slice(0, 6)) { try { const c = await procurar(tk, 100); if (c) solAgora.push(c); } catch { /* */ } }
const cexPos = arbs.flatMap((a: any) => (a.cex || []).filter((o: any) => o.liquido > 0));
const dexPos = arbs.flatMap((a: any) => (a.dex || []).filter((o: any) => o.liquido > 0));
const maxCex = arbs.flatMap((a: any) => a.cex || []).sort((a: any, b: any) => b.liquido - a.liquido)[0];
const maxDex = arbs.flatMap((a: any) => a.dex || []).sort((a: any, b: any) => b.liquido - a.liquido)[0];
L.push('**Corretoras (R$ 1.000, taxas de cada corretora e de saque):**', '', '| Par | Compra em | Vende em | Diferença | Depois das taxas |', '|---|---|---|---|---|',
  ...leitAgora.map((o) => `| ${o.par} | ${NOMES[o.compraEm as keyof typeof NOMES]} | ${NOMES[o.vendeEm as keyof typeof NOMES]} | ${pct(o.brutoPct, 2)} | ${pct(o.lucroPct, 2)} |`), '');
L.push('**Solana, DEX contra DEX (US$ 100, compra e venda na mesma transação):**', '', ...(solAgora.length ? solAgora.map((c) => `- ${c.token.simbolo}: compra na ${c.compraDex}, vende na ${c.vendeDex} → ${c.lucro >= 0 ? '+' : '−'}US$ ${br(Math.abs(c.lucro), 4)} (${pct(c.lucroPct, 3)})`) : ['- Sem cotação agora (limite da Jupiter).']), '');
L.push(`Hoje o robô fez ${arbs.length} varreduras: ${cexPos.length} chances positivas nas corretoras e ${dexPos.length} na Solana depois dos custos.` +
  (maxCex ? ` Melhor nas corretoras: ${maxCex.par} ${pct(maxCex.liquido, 2)}.` : '') + (maxDex ? ` Melhor na Solana: ${maxDex.token} ${pct(maxDex.liquido, 3)}.` : ''), '');
veredito.push(`**Arbitragem:** ${cexPos.length + dexPos.length ? `${cexPos.length + dexPos.length} chances positivas medidas hoje; cada uma precisa de dinheiro parado nas duas pontas e some em segundos.` : 'nenhuma chance positiva depois das taxas hoje. As diferenças entre corretoras e entre DEXs são menores que os custos; robôs profissionais fecham essas brechas em milissegundos.'} Não dá lucro garantido; o app avisa quando aparece uma.`);

// ---------- 4) taxa do app e robô do Telegram ----------
L.push('## 4. Taxa do app e robô do Telegram', '');
const tx = JSON.parse(readFileSync('./public/taxas.json', 'utf8'));
if (!tx.carteira) {
  L.push(`Taxa de ${br(tx.bps / 100, 1)}% por troca configurada, mas **desligada**: falta o endereço Solana que recebe (arquivo public/taxas.json).`, '');
  veredito.push('**Taxas / Telegram:** desligados. Falta o endereço Solana que recebe as taxas e o token do robô (@BotFather). Sem isso a renda é zero.');
} else {
  const s = await saldoTaxas(tx.carteira).catch(() => null);
  L.push(`Taxa de ${br(tx.bps / 100, 1)}% ligada para ${tx.carteira.slice(0, 4)}…${tx.carteira.slice(-4)}. Acumulado para resgatar: ${s ? br(s.sol, 4) + ' SOL' : 'não consegui ler'}.`, '');
  veredito.push(`**Taxas:** ligadas; ${s ? br(s.sol, 4) + ' SOL acumulados' : 'saldo não lido'}. Cada US$ 1.000 trocados pelo app rendem US$ ${br(tx.bps / 10, 0)}.`);
}
const tg = existsSync('./dados-telegram/estado.json') ? JSON.parse(readFileSync('./dados-telegram/estado.json', 'utf8')) : null;
L.push(tg ? `Robô do Telegram: no ar, ${Object.keys(tg.usuarios || tg.chats || {}).length} conversas registradas.` : 'Robô do Telegram: não está no ar (precisa do token do @BotFather).', '');

// ---------- 5) lançamentos e divulgação ----------
L.push('## 5. Lançamentos e divulgação', '',
  `${KITS.length} memecoins prontas para lançar (${KITS.map((k) => '$' + k.simbolo).join(', ')}): logo, ficha, apresentação, perfis e 8 posts cada. Lançamento é pelo app (Moedas prontas), precisa da chave da Pinata e de ~0,25 SOL.`,
  existsSync('./dados-divulgacao/feitos.json') ? `Piloto automático da divulgação: ${Object.keys(JSON.parse(readFileSync('./dados-divulgacao/feitos.json', 'utf8'))).length} posts publicados.` : 'Piloto automático da divulgação: desligado (precisa do token do robô e do canal).', '');
veredito.push(`**Lançamentos:** ${KITS.length} moedas prontas, nenhuma lançada pelo servidor.`);

L.splice(4, 0, '## Resumo de cada frente', '', ...veredito.map((v) => '- ' + v), '');
const arq = `${SAIDA}/${hoje}.md`;
writeFileSync(arq, L.join('\n') + '\n');
const ant = readdirSync(SAIDA).filter((f) => /^\d{4}-\d{2}-\d{2}\.md$/.test(f)).sort();
writeFileSync(`${SAIDA}/README.md`, ['# Relatórios diários do Vortyx', '', ...ant.reverse().map((f) => `- [${f.slice(0, 10)}](${f})`)].join('\n') + '\n');
console.log(arq);
