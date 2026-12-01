// uso: node quadro.mjs out.jpg t1 t2 ...  -> folha com os quadros nos tempos pedidos (tempo da parte animada)
import { chromium } from 'playwright';
const [out, ...ts] = process.argv.slice(2);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('ERRO', e.message));
await p.goto('file://' + process.cwd() + '/anim.html'); await p.waitForFunction('window.READY');
const imgs = [];
for (const t of ts) { await p.evaluate(t => draw(t), +t); imgs.push(await p.evaluate(() => document.getElementById('c').toDataURL('image/jpeg', .85))); }
const cols = Math.min(6, imgs.length), rows = Math.ceil(imgs.length / cols);
await p.setViewportSize({ width: cols * 360, height: rows * 640 });
await p.setContent(`<body style="margin:0;background:#000;display:grid;grid-template-columns:repeat(${cols},360px)">` + imgs.map((s, i) => `<div style="position:relative"><img src="${s}" width=360 height=640 style="display:block"><b style="position:absolute;left:4px;bottom:4px;color:#0f0;font:16px monospace;background:#000">${ts[i]}s</b></div>`).join('') + '</body>');
await p.screenshot({ path: out, type: 'jpeg', quality: 80 }); await b.close();
