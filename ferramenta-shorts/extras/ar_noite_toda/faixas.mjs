import { chromium } from 'playwright';
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('file://' + process.cwd() + '/faixas.html'); await p.evaluate(() => document.fonts.ready);
await p.screenshot({ path: 'work/faixas.png', omitBackground: true }); await b.close();
