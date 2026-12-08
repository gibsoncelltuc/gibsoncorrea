// Confere as 5 moedas prontas: símbolo aceito, textos cabem nos limites das redes, logo existe e nada promete lucro.
import { existsSync } from 'node:fs';
import { KITS, perfisKit, postsKit, fichaKit, apresentacao } from '../src/core/kits';
import { validar } from '../src/core/token';
let falhas = 0;
const ok = (c: boolean, m: string) => { console.log((c ? 'OK  ' : 'ERRO ') + m); if (!c) falhas++; };
const LIM: Record<string, number> = { 'X (Twitter)': 160, 'Telegram (grupo)': 255, Instagram: 150, TikTok: 80, Discord: 120 };
ok(KITS.length === 5 && new Set(KITS.map((k) => k.simbolo)).size === 5, '5 moedas com símbolos diferentes');
for (const k of KITS) {
  ok(validar({ nome: k.nome, simbolo: k.simbolo, decimais: 6, quantidade: 1e9, travarQuantidade: true }) === null, `${k.simbolo}: nome e símbolo válidos`);
  ok(existsSync(`public/kits/${k.id}.png`), `${k.simbolo}: logo existe`);
  ok(k.descricao.length <= 300, `${k.simbolo}: ficha cabe (${k.descricao.length}/300)`);
  ok(perfisKit(k).every((p) => p.bio.length <= LIM[p.rede] && p.usuario.length <= 15 && /^[a-z0-9_]+$/.test(p.usuario)), `${k.simbolo}: bios e usuários dentro dos limites`);
  ok(postsKit(k).every((p) => p.texto.length <= 280 || p.dia === 0), `${k.simbolo}: posts cabem no X`);
  const tudo = (apresentacao(k) + JSON.stringify(postsKit(k)) + k.descricao).toLowerCase();
  ok(!/(lucro garantido|vai valorizar|retorno garantido|100x|1000x|ficar rico)/.test(tudo), `${k.simbolo}: nenhuma promessa de lucro`);
  const fi = fichaKit(k, 'https://x/y.png', { x: 'https://x.com/a' });
  ok(fi.name === k.nome && fi.symbol === k.simbolo && fi.twitter === 'https://x.com/a' && !('telegram' in fi), `${k.simbolo}: ficha no formato da pump.fun`);
}
console.log(falhas ? `${falhas} FALHA(S)` : 'TUDO OK'); process.exit(falhas ? 1 : 0);
