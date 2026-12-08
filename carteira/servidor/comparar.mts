// Relatório final do dia: robô normal x robô de alta frequência, por estilo, com lucro bruto (antes das taxas),
// taxas pagas e lucro líquido, ganhos e perdas, e o acerto mínimo que cada estilo precisa para empatar.
// Uso: DESDE=2026-12-08T12:15:00Z npx tsx servidor/comparar.mts   → relatorios/AAAA-MM-DD-robos.md
import { readFileSync, existsSync, writeFileSync, mkdirSync } from 'node:fs';
import { ESTILOS, type Conta, type Fechada } from '../src/core/scalp';

const desde = Date.parse(process.env.DESDE || new Date(Date.now() - 12 * 3600000).toISOString());
const ler = (arq: string): Conta[] => existsSync(arq) ? JSON.parse(readFileSync(arq, 'utf8')).contas : [];
const normal = ler('./dados-scalp/estado.json');
const hft = (process.env.PASTAS_HFT || './dados-hft,./dados-hft2').split(',').flatMap((p) => ler(p + '/estado.json'));
// taxa de cada operação: pump.fun 1,25% + PumpPortal 0,5% em cada lado + 0,0003 SOL de prioridade por lado; DEX (Hype) 0,3% + 0,5%
const taxa = (x: Fechada) => { const p = x.estilo === 'hype' ? 0.008 : 0.0175; return x.solIn * p + x.solOut * p + 0.0006; };
const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });
const s = (v: number, d = 4) => `${v >= 0 ? '+' : ''}${br(v, d)}`;
function linhas(contas: Conta[], nome: string) {
  const L = [`## ${nome}`, '', '| Estilo | Operações | Ganhos / perdas | Acerto | Ganho médio / perda média | Acerto p/ empatar | Lucro bruto | Taxas | **Lucro líquido** |', '|---|---|---|---|---|---|---|---|---|'];
  let tb = 0, tt = 0, tl = 0, to = 0;
  for (const e of ESTILOS) {
    const fs = contas.filter((c) => c.estilo === e.id).flatMap((c) => c.fechadas).filter((x) => x.t0 >= desde);
    if (!fs.length) continue;
    const g = fs.filter((x) => x.lucroSol > 0), p = fs.filter((x) => x.lucroSol <= 0);
    const gm = g.length ? g.reduce((a, x) => a + x.lucroSol / x.solIn, 0) / g.length : 0, pm = p.length ? p.reduce((a, x) => a + x.lucroSol / x.solIn, 0) / p.length : 0;
    const liq = fs.reduce((a, x) => a + x.lucroSol, 0), tx = fs.reduce((a, x) => a + taxa(x), 0);
    tb += liq + tx; tt += tx; tl += liq; to += fs.length;
    L.push(`| ${e.nome} | ${fs.length} | ${g.length} / ${p.length} | ${br(g.length / fs.length * 100, 0)}% | +${br(gm * 100, 1)}% / ${br(pm * 100, 1)}% | ${gm - pm ? br(-pm / (gm - pm) * 100, 0) + '%' : '-'} | ${s(liq + tx)} SOL | ${br(tx, 4)} SOL | **${s(liq)} SOL** |`);
  }
  L.push(`| **Total** | ${to} | | | | | ${s(tb)} SOL | ${br(tt, 4)} SOL | **${s(tl)} SOL** |`, '');
  return L;
}
const dia = new Date().toLocaleDateString('sv-SE', { timeZone: 'America/Sao_Paulo' });
const L = [`# Robôs demo de ${new Date(desde).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })} até ${new Date().toLocaleTimeString('pt-BR', { timeZone: 'America/Sao_Paulo' })}`, '',
  'Dinheiro de demonstração, preços e custos reais. Lucro bruto = antes das taxas; líquido = depois das taxas (o que sobraria no bolso). "Acerto p/ empatar" = acerto mínimo que, com o ganho e a perda médios do estilo, zera o resultado.', '',
  ...linhas(normal, 'Robô normal (radar 4 s, analista 2 s, operador 1 s, até 3 posições por estilo)'),
  ...linhas(hft, 'Robô de alta frequência (radar 1 s, analista 1 s, operador 0,25 s, até 10 posições por estilo)')];
mkdirSync('./relatorios', { recursive: true });
writeFileSync(process.env.SAIDA || `./relatorios/${dia}-robos.md`, L.join('\n') + '\n');
console.log(L.join('\n'));
