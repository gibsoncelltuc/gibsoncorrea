import { chromium } from 'playwright'; import http from 'http'; import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const root = path.dirname(fileURLToPath(import.meta.url));
const types = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json' };
const srv = http.createServer((qq, s) => { const p = path.join(root, decodeURIComponent(qq.url.split('?')[0])); if (!fs.existsSync(p)) { s.writeHead(404); return s.end(); } s.writeHead(200, { 'Content-Type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(s); }).listen(0);
await new Promise(r => srv.on('listening', r));
const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const pg = await br.newPage({ viewport: { width: +(process.env.PW||1080), height: +(process.env.PH||1920) } });
await pg.goto(`http://localhost:${srv.address().port}/index.html?w=${process.env.PW||1080}&h=${process.env.PH||1920}&sr=0${process.env.QX||''}&d=data/`);
await pg.waitForFunction(() => window.ready || window.err, null, { timeout: 600000 });
for (const f of (process.env.FR || '3300,3305,1000,1005,100,105').split(',').map(Number)) {
  const t = await pg.evaluate((f) => { const R = window.__r; const a = performance.now(); window.renderFrame(f); const gl = document.querySelector('canvas').getContext('webgl2'); const px = new Uint8Array(4); gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px); const b = performance.now(); const d = window.getFrameDataURL(0.92); const c = performance.now(); const i = window.R.info.render; let n=0; return [f, (b-a)|0, (c-b)|0, i.calls, i.triangles]; }, f);
  console.log(JSON.stringify(t));
}
await br.close(); srv.close();
