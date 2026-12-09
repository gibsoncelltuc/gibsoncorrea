// uso: node render3d.mjs <saida> <a-b> [w h q]   (renderiza o episodio 3D no navegador, animacao em codigo)
import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const [,, outdir, spec, w = '540', h = '960', q = '0.93'] = process.argv;
const root = path.dirname(fileURLToPath(import.meta.url)); fs.mkdirSync(outdir, { recursive: true });
const [a, b] = spec.split('-').map(Number);
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json' };
const srv = http.createServer((qq, s) => { const p = path.join(root, decodeURIComponent(qq.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); }
  s.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await br.newPage({ viewport: { width: +w, height: +h } });
pg.on('console', m => console.log('PAGE', m.text())); pg.on('pageerror', e => console.log('ERR', e.message));
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=${w}&h=${h}&sr=${process.env.SR || 0}${process.env.QX || ''}&d=${process.env.DATA || "data/"}`);
await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 600000 });
if (await pg.evaluate(() => window.err)) { console.log('page error'); process.exit(1); }
const t0 = Date.now(); let n = 0;
for (let f = a; f <= b; f += +(process.env.STEP || 1)) {
  const fn = path.join(outdir, `f_${String(f).padStart(4, '0')}.jpg`); if (process.env.RESUME && fs.existsSync(fn)) continue;
  const d = await pg.evaluate(([f, q]) => { window.renderFrame(f); return window.getFrameDataURL(q); }, [f, +q]);
  fs.writeFileSync(fn, Buffer.from(d.split(',')[1], 'base64')); n++;
  if (process.env.DBG) console.log('DBG', JSON.stringify(await pg.evaluate(() => window.dbg2())));
  if (process.env.PICK) for (const p of process.env.PICK.split(';')) console.log('PICK', p, JSON.stringify(await pg.evaluate((p) => window.pick(...p.split(',').map(Number)), p)));
}
console.log(`done ${n} frames, ${((Date.now() - t0) / Math.max(1, n) / 1000).toFixed(3)} s/frame`);
await br.close(); srv.close();
