// uso: node quadro.mjs saida.jpg t1 t2 ...  -> folha com a camada da bonequinha sobre o fundo real nos tempos pedidos
import { chromium } from 'playwright'; import { execSync } from 'child_process'; import fs from 'fs';
const [out, ...ts] = process.argv.slice(2);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('ERRO', e.message)); p.on('console', m => m.type() == 'error' && console.log('console', m.text()));
await p.goto('http://localhost:8765/overlay.html'); await p.waitForFunction('window.READY');
const imgs = [];
for (const t of ts) { execSync(`ffmpeg -v error -y -ss ${t} -i work/fundo.mp4 -frames:v 1 -q:v 3 work/_q.jpg`);
  const bg = 'data:image/jpeg;base64,' + fs.readFileSync('work/_q.jpg').toString('base64');
  await p.evaluate(async t => { await prep(t); draw(t) }, +t); imgs.push([bg, await p.evaluate(() => document.getElementById('c').toDataURL('image/png'))]); }
const cols = Math.min(6, imgs.length), rows = Math.ceil(imgs.length / cols);
await p.setViewportSize({ width: cols * 360, height: rows * 640 });
await p.setContent(`<body style="margin:0;background:#000;display:grid;grid-template-columns:repeat(${cols},360px)">` + imgs.map((s, i) => `<div style="position:relative;width:360px;height:640px"><img src="${s[0]}" width=360 height=640 style="position:absolute"><img src="${s[1]}" width=360 height=640 style="position:absolute"><b style="position:absolute;left:4px;bottom:14px;color:#0f0;font:16px monospace;background:#000">${ts[i]}s</b></div>`).join('') + '</body>');
await p.screenshot({ path: out, type: 'jpeg', quality: 82 }); await b.close();
