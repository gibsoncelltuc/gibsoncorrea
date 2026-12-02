// renderiza a camada (PNG com transparencia, 30 fps) e ja compoe sobre work/fundo.mp4 -> work/video.mp4 (sem audio); grava sfx.json
import { chromium } from 'playwright'; import { spawn } from 'child_process'; import fs from 'fs';
const N = 1473;
const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-i', 'work/fundo.mp4', '-f', 'image2pipe', '-c:v', 'png', '-framerate', '30', '-i', '-', '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-frames:v', String(N), '-r', '30', '-c:v', 'libx264', '-crf', '13', '-preset', 'slow', 'work/video.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => { console.log('ERRO', e.message); process.exit(1) });
await p.goto('http://localhost:8765/overlay.html'); await p.waitForFunction('window.READY');
for (let f = 0; f < N; f++) {
  const d = await p.evaluate(async t => { await prep(t); draw(t); return document.getElementById('c').toDataURL('image/png') }, f / 30);
  if (!ff.stdin.write(Buffer.from(d.slice(22), 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
  if (f % 300 == 0) console.log('quadro', f);
}
fs.writeFileSync('sfx.json', JSON.stringify(await p.evaluate(() => SFX.sort((a, b) => a.t - b.t))));
ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('ok');
