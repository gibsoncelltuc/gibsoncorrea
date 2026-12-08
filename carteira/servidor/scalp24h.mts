// Vyx Scalp 24 horas por dia (servidor). Mesmo motor do app.
// Demo (padrão):   npx tsx servidor/scalp24h.mts
// Real:            REAL=1 CHAVE=<chave privada base58 de uma carteira SÓ para o robô> npx tsx servidor/scalp24h.mts
// Opcionais:       PUMPPORTAL_KEY=<chave da PumpPortal com 0,02 SOL> (negócios carteira a carteira, ao vivo)
//                  TAMANHO=0.1 (SOL por operação) MAX_ABERTAS=3 PERDA_DIA=0.3 ESTILO=recuo PASTA=./dados HORAS=0 (0 = sem fim)
import { writeFileSync, readFileSync, existsSync, mkdirSync, appendFileSync } from 'node:fs';
import { Keypair } from '@solana/web3.js';
import bs58 from 'bs58';
import { Motor } from '../src/core/motorScalp';
import { executorReal } from '../src/core/scalpReal';
import { ESTILOS } from '../src/core/scalp';
import { lerTudo, calcular, TAXAS_PADRAO } from '../src/core/arbitragem';
import { procurar, TOKENS } from '../src/core/arbsol';

const PASTA = process.env.PASTA || './dados-scalp';
mkdirSync(PASTA, { recursive: true });
const ESTADO = PASTA + '/estado.json', RELAT = PASTA + '/RELATORIO_SCALP.md';
const real = process.env.REAL === '1';
let executor;
if (real) {
  if (!process.env.CHAVE) { console.error('REAL=1 precisa de CHAVE'); process.exit(1); }
  const dono = Keypair.fromSecretKey(bs58.decode(process.env.CHAVE));
  executor = executorReal(dono, process.env.RPC || undefined);
  console.log('MODO REAL com a carteira', dono.publicKey.toBase58());
}
const DIARIO = process.env.DIARIO || './dados-diario';
mkdirSync(DIARIO, { recursive: true });
const dia = () => new Date().toLocaleDateString('sv-SE', { timeZone: 'America/Sao_Paulo' });
const salvo = existsSync(ESTADO) ? JSON.parse(readFileSync(ESTADO, 'utf8')) : null;
const motor = new Motor({
  servidor: true,
  executor,
  contas: salvo?.contas,
  config: { tamanhoSol: +(process.env.TAMANHO || 0.1), maxAbertas: +(process.env.MAX_ABERTAS || 3), perdaMaxDiaSol: +(process.env.PERDA_DIA || 0.3), estiloReal: process.env.ESTILO || 'recuo', real },
  aoHype: (l) => { writeFileSync(DIARIO + '/hype-ultimo.json', JSON.stringify(l)); appendFileSync(`${DIARIO}/hype-${dia()}.jsonl`, JSON.stringify(l) + '\n'); },
  log: (s) => { if (!/^\[(nova)\]/.test(s)) console.log(new Date().toISOString().slice(11, 19), s); },
});
if (salvo?.inicio) motor.inicio = salvo.inicio;
motor.iniciar();

const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
function relatorio() {
  const h = (Date.now() - motor.inicio) / 3600000;
  const L = [`# Vyx Scalp — relatório`, '', `${br(h, 1)} h rodando · SOL a US$ ${br(motor.solUsd)} · ${motor.cont.novas} moedas novas vistas ao vivo · ${motor.cont.analisadas} analisadas · ${motor.cont.aprovadas} aprovadas · ${motor.cont.reprovadas} reprovadas · ${motor.vigiadas().length} vigiadas agora`, '',
    `Custos considerados em cada operação: taxa da pump.fun ${br(1.25)}% + PumpPortal 0,5% por lado + prioridade 0,0003 SOL; entrada no preço da leitura SEGUINTE à decisão (atraso real).`, '',
    '| Estilo | Operações | Acerto | Resultado | Em US$ | Abertas | Melhor | Pior |', '|---|---|---|---|---|---|---|---|'];
  for (const p of motor.placar()) {
    if (p.real && !real) continue;
    const pct = (f?: { lucroSol: number; solIn: number; simbolo: string }) => f ? `${f.simbolo} ${f.lucroSol >= 0 ? '+' : ''}${br(f.lucroSol / f.solIn * 100, 1)}%` : '-';
    L.push(`| ${p.nome}${p.real ? ' (REAL)' : ''} | ${p.ops} | ${p.ops ? br(p.ganhos / p.ops * 100, 0) + '%' : '-'} | ${p.lucroSol >= 0 ? '+' : ''}${br(p.lucroSol, 4)} SOL | ${p.lucroUsd >= 0 ? '+' : '−'}US$ ${br(Math.abs(p.lucroUsd))} | ${p.abertas} | ${pct(p.melhor)} | ${pct(p.pior)} |`);
  }
  L.push('', '## Estilos', ...ESTILOS.map((e) => `- **${e.nome}**: ${e.desc}`));
  L.push('', '## Últimas operações', ...motor.contas.flatMap((c) => c.fechadas.slice(0, 15)).sort((a, b) => b.t1 - a.t1).slice(0, 30)
    .map((f) => `- ${new Date(f.t1).toLocaleTimeString('pt-BR', { timeZone: 'America/Sao_Paulo' })} ${ESTILOS.find((e) => e.id === f.estilo)?.nome}${f.real ? ' REAL' : ''}: ${f.simbolo} ${f.lucroSol >= 0 ? '+' : ''}${br(f.lucroSol / f.solIn * 100, 1)}% (${f.motivo}, ${Math.round((f.t1 - f.t0) / 1000)} s) — entrou porque ${f.motivoIn}`));
  L.push('', '## Reprovadas recentes (por quê)', ...motor.eventos.filter((e) => e.tipo === 'reprovada').slice(0, 15).map((e) => '- ' + e.txt));
  writeFileSync(RELAT, L.join('\n'));
  writeFileSync(ESTADO, JSON.stringify({ inicio: motor.inicio, contas: motor.contas }));
}
setInterval(relatorio, 60000);

// ---------- arbitragem a cada 10 min (o hype de 30 em 30 min fica no motor e é salvo em aoHype) ----------
let rodadaArb = 0;
async function arbitragem() {
  const reg: any = { t: Date.now(), cex: [], dex: [] };
  try {
    const r = await lerTudo();
    reg.falhas = r.falhas;
    reg.cex = calcular(r.ofertas, 1000, TAXAS_PADRAO).map((o) => ({ par: o.par, compra: o.compraEm, vende: o.vendeEm, bruto: +o.brutoPct.toFixed(3), liquido: +o.lucroPct.toFixed(3) }));
  } catch (e) { reg.erroCex = (e as Error).message; }
  if (rodadaArb++ % 3 === 0) { // Solana (Jupiter, DEX contra DEX) a cada 30 min, poucos tokens: a cota grátis da Jupiter é pequena
    for (const tk of TOKENS.slice(0, 6)) {
      try { const c = await procurar(tk, 100); if (c) reg.dex.push({ token: tk.simbolo, compra: c.compraDex, vende: c.vendeDex, liquidoUsd: +c.lucro.toFixed(4), liquido: +c.lucroPct.toFixed(3) }); } catch { /* sem cotação */ }
    }
  }
  appendFileSync(`${DIARIO}/arb-${dia()}.jsonl`, JSON.stringify(reg) + '\n');
}
setTimeout(arbitragem, 20000); setInterval(arbitragem, 10 * 60000);
const horas = +(process.env.HORAS || 0);
if (horas) setTimeout(() => { relatorio(); motor.parar(); process.exit(0); }, horas * 3600000);
process.on('SIGINT', () => { relatorio(); process.exit(0); });
process.on('SIGTERM', () => { relatorio(); process.exit(0); });
