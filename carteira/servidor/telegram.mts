// Robô do Telegram do Vortyx, 24 h. Sem custódia: analisa e manda comprar pelo app (taxa de operação do app).
// 1) No Telegram fale com @BotFather, mande /newbot e copie o token.
// 2) TG_TOKEN=<token> npx tsx servidor/telegram.mts
// Opcionais: TG_CANAL=@seucanal (alertas automáticos; o robô precisa ser administrador do canal)
//            SITE=https://seu-endereco/  PASTA=./dados-telegram
import { writeFileSync, readFileSync, existsSync, mkdirSync } from 'node:fs';
import { Motor } from '../src/core/motorScalp';
import { RoboTg, apiTg, corpoMensagem, type Saida } from '../src/core/robotg';

const TOKEN = process.env.TG_TOKEN;
if (!TOKEN) { console.error('Falta TG_TOKEN (crie o robô com o @BotFather e cole o token).'); process.exit(1); }
const PASTA = process.env.PASTA || './dados-telegram'; mkdirSync(PASTA, { recursive: true });
const ARQ = PASTA + '/estado.json';
const cfg = JSON.parse(readFileSync(new URL('../public/taxas.json', import.meta.url), 'utf8'));
const tg = apiTg(TOKEN);
const eu = await tg('getMe');
console.log('Robô no ar: @' + eu.username);
let fila: Saida[] = [];
const robo: RoboTg = new RoboTg(new Motor({ servidor: true, aoNotar: (m) => { const a = robo.anuncio(m); if (a) fila.push(a); } }), { site: process.env.SITE || cfg.site, bps: cfg.bps, usuario: eu.username, canal: process.env.TG_CANAL, estado: existsSync(ARQ) ? JSON.parse(readFileSync(ARQ, 'utf8')) : undefined });
(robo as any).motor.iniciar();
await tg('setMyCommands', { commands: [['quentes', 'Moedas com mais volume agora'], ['novas', 'Lançamentos aprovados'], ['analisar', 'Análise anti-golpe de uma moeda'], ['comprar', 'Comprar pelo app'], ['placar', 'Robô de scalp (demo)'], ['convidar', 'Seu link de convite'], ['taxas', 'Quanto custa'], ['ajuda', 'Como funciona']].map(([command, description]) => ({ command, description })) });
const mandar = async (s: Saida) => { try { await tg('sendMessage', corpoMensagem(s)); } catch (e) { console.error('envio falhou:', (e as Error).message); } };
// alertas do canal: no máximo 1 a cada 3 minutos para não virar spam
setInterval(() => { const a = fila.shift(); if (a) mandar(a); fila = fila.slice(-5); }, 180000);
setInterval(() => writeFileSync(ARQ, JSON.stringify(robo.estado)), 30000);
let offset = 0;
for (;;) {
  try {
    const ups = await tg('getUpdates', { offset, timeout: 50, allowed_updates: ['message'] });
    for (const u of ups) { offset = u.update_id + 1; for (const s of robo.responder(u)) await mandar(s); }
  } catch (e) { console.error('Telegram:', (e as Error).message); await new Promise((r) => setTimeout(r, 5000)); }
}
