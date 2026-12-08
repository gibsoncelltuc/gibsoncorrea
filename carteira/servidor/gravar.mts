// Grava TODOS os negócios da pump.fun (rede ao vivo) + nascimentos + notas do analista, para testar estratégias de scalp depois.
// Uso: HORAS=1.5 PASTA=/tmp/gravacao npx tsx servidor/gravar.mts
import { createWriteStream, mkdirSync } from 'node:fs';
import { Motor } from '../src/core/motorScalp';
const PASTA = process.env.PASTA || './gravacao';
mkdirSync(PASTA, { recursive: true });
const neg = createWriteStream(PASTA + '/negocios.jsonl', { flags: 'a' });
const ev = createWriteStream(PASTA + '/eventos.jsonl', { flags: 'a' });
let n = 0;
const motor = new Motor({
  servidor: true,
  config: { tamanhoSol: 0.1 },
  aoNegocio: (m, c, b, s, k, vs, vt) => { n++; neg.write(JSON.stringify([Date.now(), m, c.slice(0, 8), b ? 1 : 0, +s.toFixed(6), Math.round(k), +vs.toFixed(4), Math.round(vt)]) + '\n'); },
  aoNascer: (m) => ev.write(JSON.stringify({ t: Date.now(), tipo: 'nasceu', mint: m.mint, simbolo: m.simbolo, criador: m.criador?.slice(0, 8), devPct: m.devPct }) + '\n'),
  aoNotar: (m) => ev.write(JSON.stringify({ t: Date.now(), tipo: 'nota', mint: m.mint, simbolo: m.simbolo, nota: m.nota, estado: m.estado, devVendeu: m.devVendeu, fonte: m.fonte, falhas: m.checagens.filter((c) => c.ok === false).map((c) => c.nome) }) + '\n'),
});
motor.iniciar();
setInterval(() => console.log(new Date().toISOString().slice(11, 19), 'negócios gravados', n, 'moedas no radar', motor.moedas.size, 'aprovadas', motor.cont.aprovadas), 60000);
setTimeout(() => { motor.parar(); neg.end(); ev.end(); setTimeout(() => process.exit(0), 1000); }, +(process.env.HORAS || 1.5) * 3600000);
