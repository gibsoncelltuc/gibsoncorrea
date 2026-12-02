// grava work/estado.json: pose da bonequinha 3D nos quadros pares em que ela aparece (o Blender renderiza a partir disso)
import { chromium } from 'playwright'; import fs from 'fs';
const b = await chromium.launch(); const p = await b.newPage(); p.on('pageerror', e => console.log('ERRO', e.message));
await p.goto('file://' + process.cwd() + '/overlay.html'); await p.waitForFunction('window.READY');
const E = await p.evaluate(() => { const o = []; for (let f = 0; f < Math.round(DATA.dur * 30); f += 2) { const t = f / 30, e = estado(t); if (e) o.push({ f, t, pose: e.pose, from: e.from || e.pose, k: e.k, talk: +e.talk.toFixed(3), falando: e.falando, wave: e.wave || 0, wide: e.wide || 0, olha: e.olha || 0 }) } return o });
fs.writeFileSync('work/estado.json', JSON.stringify(E)); console.log(E.length, 'quadros'); await b.close();
