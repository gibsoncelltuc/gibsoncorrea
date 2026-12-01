// renderiza a parte animada (30 fps) direto para um mp4 sem audio e grava os instantes dos efeitos em sfx.json
import { chromium } from 'playwright'; import { spawn } from 'child_process'; import fs from 'fs';
const N = +process.argv[3] || 1975, out = process.argv[2];
const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', '30', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] });
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => { console.log('ERRO', e.message); process.exit(1) });
await p.goto('file://' + process.cwd() + '/anim.html'); await p.waitForFunction('window.READY');
for (let f = 0; f < N; f++) {
  const d = await p.evaluate(t => { draw(t); return document.getElementById('c').toDataURL('image/jpeg', .96) }, f / 30);
  if (!ff.stdin.write(Buffer.from(d.slice(23), 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  if (f % 300 == 0) console.log('quadro', f);
}
fs.writeFileSync('sfx.json', JSON.stringify(await p.evaluate(() => SFX.sort((a, b) => a.t - b.t))));
ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('ok');
