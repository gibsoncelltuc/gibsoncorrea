// Piloto automático da campanha, 24 h: posta cada item do calendário na hora marcada.
// Uso: LANCAMENTO=2026-12-20 TG_TOKEN=<token do robô> TG_CANAL=@seucanal npx tsx servidor/divulgar.mts
// Opcionais: DISCORD=<link do webhook>  ROBO=@seurobo  SITE=https://...  NOME=Vortyx  USUARIO=vortyxapp  AJUSTAR=1 (aplica nome e descrição no canal)
//            X: X_API_KEY X_API_SECRET X_TOKEN X_TOKEN_SECRET (conta de desenvolvedor em developer.x.com, app com permissão de escrita)
//            SECO=1 só mostra o que postaria, sem postar
import { createHmac, randomBytes } from 'node:crypto';
import { writeFileSync, readFileSync, existsSync, mkdirSync } from 'node:fs';
import { campanha, perfis, vencidos, quando, telegramPostar, telegramAjustar, telegramFixar, discordPostar, MARCA_PADRAO, type Marca } from '../src/core/divulgacao';

const E = process.env;
if (!E.LANCAMENTO || !/^\d{4}-\d{2}-\d{2}$/.test(E.LANCAMENTO)) { console.error('Falta LANCAMENTO=AAAA-MM-DD (dia do lançamento).'); process.exit(1); }
const marca: Marca = { nome: E.NOME || MARCA_PADRAO.nome, usuario: E.USUARIO || MARCA_PADRAO.usuario, site: E.SITE || MARCA_PADRAO.site, robo: E.ROBO || '', canal: E.TG_CANAL || '' };
const PASTA = E.PASTA || './dados-divulgacao'; mkdirSync(PASTA, { recursive: true });
const ARQ = PASTA + '/feitos.json';
const feitos: Record<string, Record<string, number>> = existsSync(ARQ) ? JSON.parse(readFileSync(ARQ, 'utf8')) : {};
const posts = campanha(marca);

// X (Twitter): assinatura OAuth 1.0a
const pe = (s: string) => encodeURIComponent(s).replace(/[!'()*]/g, (c) => '%' + c.charCodeAt(0).toString(16).toUpperCase());
export function cabecalhoX(metodo: string, url: string, k: { key: string; secret: string; token: string; tokenSecret: string }, nonce = randomBytes(16).toString('hex'), ts = Math.floor(Date.now() / 1000)) {
  const o: Record<string, string> = { oauth_consumer_key: k.key, oauth_nonce: nonce, oauth_signature_method: 'HMAC-SHA1', oauth_timestamp: String(ts), oauth_token: k.token, oauth_version: '1.0' };
  const base = [metodo, pe(url), pe(Object.keys(o).sort().map((x) => `${pe(x)}=${pe(o[x])}`).join('&'))].join('&');
  o.oauth_signature = createHmac('sha1', `${pe(k.secret)}&${pe(k.tokenSecret)}`).update(base).digest('base64');
  return 'OAuth ' + Object.keys(o).sort().map((x) => `${pe(x)}="${pe(o[x])}"`).join(', ');
}
async function xPostar(texto: string) {
  const url = 'https://api.x.com/2/tweets';
  const r = await fetch(url, { method: 'POST', headers: { authorization: cabecalhoX('POST', url, { key: E.X_API_KEY!, secret: E.X_API_SECRET!, token: E.X_TOKEN!, tokenSecret: E.X_TOKEN_SECRET! }), 'content-type': 'application/json' }, body: JSON.stringify({ text: texto.slice(0, 280) }) });
  if (!r.ok) throw new Error(`X recusou (${r.status}): ${(await r.text()).slice(0, 200)}`);
}
const redes: Record<string, (p: (typeof posts)[number]) => Promise<void>> = {};
if (E.TG_TOKEN && E.TG_CANAL) redes.telegram = async (p) => { const m = await telegramPostar(E.TG_TOKEN!, E.TG_CANAL!, p.longo); if (p.id === 'l1') await telegramFixar(E.TG_TOKEN!, E.TG_CANAL!, m.message_id).catch(() => {}); };
if (E.DISCORD) redes.discord = (p) => discordPostar(E.DISCORD!, p.longo);
if (E.X_API_KEY && E.X_API_SECRET && E.X_TOKEN && E.X_TOKEN_SECRET) redes.x = (p) => xPostar(p.curto);
if (!Object.keys(redes).length && !E.SECO) { console.error('Nenhuma rede ligada. Configure TG_TOKEN + TG_CANAL, DISCORD ou as 4 chaves do X.'); process.exit(1); }

const hora = () => new Date().toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' });
console.log(`Campanha de ${marca.nome}: ${posts.length} posts, lançamento ${E.LANCAMENTO}, redes: ${Object.keys(redes).join(', ') || '(seco)'}`);
for (const p of posts) console.log(' ', new Date(quando(p, E.LANCAMENTO)).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' }), '·', p.titulo);
if (E.AJUSTAR && redes.telegram) await telegramAjustar(E.TG_TOKEN!, E.TG_CANAL!, perfis(marca).find((x) => x.id === 'telegram')!).then(() => console.log('Canal do Telegram ajustado (nome e descrição).')).catch((e) => console.error('ajuste do canal:', e.message));
async function ciclo() {
  for (const rede of E.SECO ? ['seco'] : Object.keys(redes)) {
    for (const p of vencidos(posts, { lancamento: E.LANCAMENTO!, feitos }, rede)) {
      try {
        if (E.SECO) console.log(hora(), '[seco]', p.titulo, '\n' + p.longo + '\n'); else await redes[rede](p);
        (feitos[p.id] ||= {})[rede] = Date.now(); writeFileSync(ARQ, JSON.stringify(feitos));
        console.log(hora(), `postado em ${rede}: ${p.titulo}`);
      } catch (e) { console.error(hora(), `falhou em ${rede}: ${p.titulo}:`, (e as Error).message); }
    }
  }
}
if (!E.SO_TESTE) { await ciclo(); setInterval(ciclo, 60000); }
