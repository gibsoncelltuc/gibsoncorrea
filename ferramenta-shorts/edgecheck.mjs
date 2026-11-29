// FISICA E CARTA (29/11): pe enterrado, personagem flutuando, personagem DENTRO de objeto solido, e CARTA CORTADA (29/11, bug do dinheiro no porco): o personagem e' desenhado numa carta de tamanho fixo; se o desenho (mao, objeto, arma)
// encosta na borda da carta, ele aparece CORTADO no video. uso: node edgecheck.mjs [passo=3]  (depois de build3.sh <id>) -> exit 1 se cortar
import { launch } from './launch.mjs'; import http from 'http'; import fs from 'fs'; import path from 'path'; import url from 'url';
const { TOTAL } = await import(url.pathToFileURL(path.resolve('web/story.js')).href);
const step = +(process.argv[2] || 3), root = path.resolve('web');
const srv = http.createServer((q, s) => { const p = path.join(root, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': p.endsWith('.js') || p.endsWith('.mjs') ? 'text/javascript' : p.endsWith('.html') ? 'text/html' : 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const b = await launch(); const pg = await b.newPage({ viewport: { width: 540, height: 960 } }); pg.on('pageerror', e => console.log('PAGE ERROR', e.message));
await pg.addInitScript(() => { window.INSPECT = true; });
await pg.goto(`http://localhost:${srv.address().port}/index.html`); await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 180000 });
const bad = [];
for (let f = 0; f < TOTAL; f += step) {
  const r = await pg.evaluate((f) => { const o = window.inspectFrame(f); return (o.actors || []).map((a) => (a.edge || a.chao || a.dentro) ? { id: a.id, edge: [a.edge && 'borda-' + a.edge, a.chao, a.dentro].filter(Boolean).join(' / '), vis: a.visible } : null).filter(Boolean); }, f);
  for (const a of r) if (a.vis > 0.5) bad.push(`f${f} (${(f / 30).toFixed(1)}s) ${a.id} problema: ${a.edge}`);
}
await b.close(); srv.close();
const G = {}; for (const x of bad) { const m = x.match(/^f(\d+) \S+ (\S+) problema: (.+)$/); const k = m[2] + ': ' + m[3].replace(/[\d.]+ m/g, ''); (G[k] = G[k] || []).push(+m[1]); }
  console.log(Object.entries(G).map(([k, v]) => `${k}: ${v.length} quadros (${(v[0] / 30).toFixed(1)}s a ${(v[v.length - 1] / 30).toFixed(1)}s)`).join('\n'));
if (process.env.DET) console.log(bad.join('\n')); if (!bad.length) console.log('nenhum personagem cortado pela borda da carta'); console.log(`CARTAS: ${bad.length} quadros com corte`); process.exit(bad.length ? 1 : 0);
