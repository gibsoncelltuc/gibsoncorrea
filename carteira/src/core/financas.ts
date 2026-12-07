// Gestão financeira: extrato de gastos, resumo do mês e o assistente de economia (roda no aparelho)
export interface Gasto {
  id: string;
  t: number;
  valorBRL: number;
  valorUSD: number;
  moeda: 'USDT' | 'USDC' | 'BRL';
  loja: string;
  cidade: string;
  categoria: string;
  via: string; // por onde pagou (parceiro)
  litros?: number; // combustível
  lat?: number;
  lon?: number;
}

export const gastos = (): Gasto[] => JSON.parse(localStorage.getItem('gastos') || '[]');
export function salvarGasto(g: Gasto) {
  localStorage.setItem('gastos', JSON.stringify([g, ...gastos().filter((x) => x.id !== g.id)].slice(0, 3000)));
}
export function apagarGasto(id: string) {
  localStorage.setItem('gastos', JSON.stringify(gastos().filter((x) => x.id !== id)));
}

export const orcamento = (): number => Number(localStorage.getItem('orcamento') || '0');
export const salvarOrcamento = (v: number) => localStorage.setItem('orcamento', String(v));

const inicioMes = (d: Date, delta = 0) => new Date(d.getFullYear(), d.getMonth() + delta, 1).getTime();

export interface Resumo { total: number; totalUSD: number; porCat: [string, number][]; qtd: number; anterior: number; anteriorPorCat: Record<string, number>; diasPassados: number; diasNoMes: number }

export function resumo(lista = gastos(), hoje = new Date()): Resumo {
  const ini = inicioMes(hoje), iniAnt = inicioMes(hoje, -1), fim = inicioMes(hoje, 1);
  const mes = lista.filter((g) => g.t >= ini && g.t < fim);
  const ant = lista.filter((g) => g.t >= iniAnt && g.t < ini);
  const soma = (l: Gasto[]) => l.reduce((s, g) => s + g.valorBRL, 0);
  const cat = (l: Gasto[]) => l.reduce<Record<string, number>>((o, g) => ((o[g.categoria] = (o[g.categoria] || 0) + g.valorBRL), o), {});
  return {
    total: soma(mes),
    totalUSD: mes.reduce((s, g) => s + g.valorUSD, 0),
    porCat: Object.entries(cat(mes)).sort((a, b) => b[1] - a[1]),
    qtd: mes.length,
    anterior: soma(ant),
    anteriorPorCat: cat(ant),
    diasPassados: hoje.getDate(),
    diasNoMes: new Date(hoje.getFullYear(), hoje.getMonth() + 1, 0).getDate(),
  };
}

export interface Dica { icone: string; titulo: string; texto: string; tipo: 'alerta' | 'economia' | 'info' }

const r = (v: number) => v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

// O "assistente": regras que olham o seu histórico e apontam onde dá para economizar
export function dicas(lista = gastos(), hoje = new Date()): Dica[] {
  const d: Dica[] = [];
  const s = resumo(lista, hoje);
  const meta = orcamento();

  if (!lista.length) {
    return [{ icone: 'info', tipo: 'info', titulo: 'Comece a usar', texto: 'Cada pagamento que você fizer pelo Pagar entra aqui. Com uns 10 pagamentos eu já começo a achar onde dá para economizar.' }];
  }

  // Ritmo do mês e orçamento
  const projecao = s.diasPassados ? (s.total / s.diasPassados) * s.diasNoMes : s.total;
  if (meta > 0) {
    if (s.total >= meta) d.push({ icone: 'alerta', tipo: 'alerta', titulo: 'Orçamento estourado', texto: `Você já gastou ${r(s.total)} de ${r(meta)} este mês.` });
    else if (projecao > meta) d.push({ icone: 'alerta', tipo: 'alerta', titulo: 'No ritmo de passar do limite', texto: `Nesse ritmo o mês fecha em ${r(projecao)}, acima da meta de ${r(meta)}. Dá para gastar ${r((meta - s.total) / Math.max(1, s.diasNoMes - s.diasPassados))} por dia até o fim do mês.` });
    else d.push({ icone: 'check', tipo: 'economia', titulo: 'Dentro da meta', texto: `Projeção do mês: ${r(projecao)} (meta ${r(meta)}). Sobram uns ${r(meta - projecao)}.` });
  } else if (s.anterior > 0 && projecao > s.anterior * 1.1) {
    d.push({ icone: 'alerta', tipo: 'alerta', titulo: 'Gastando mais que no mês passado', texto: `Projeção de ${r(projecao)} contra ${r(s.anterior)} no mês passado.` });
  }

  // Categoria que mais cresceu
  let pior: [string, number] | null = null;
  for (const [c, v] of s.porCat) {
    const a = s.anteriorPorCat[c] || 0;
    const proj = (v / Math.max(1, s.diasPassados)) * s.diasNoMes;
    if (a > 50 && proj > a * 1.25 && (!pior || proj - a > pior[1])) pior = [c, proj - a];
  }
  if (pior) d.push({ icone: 'grafico', tipo: 'alerta', titulo: `${pior[0]} subiu`, texto: `Está indo para uns ${r(pior[1])} a mais que no mês passado nessa categoria.` });

  // Gastinhos pequenos que somam muito
  const mes = lista.filter((g) => g.t >= inicioMes(hoje));
  const pequenos = mes.filter((g) => g.valorBRL < 30);
  const somaPeq = pequenos.reduce((a, g) => a + g.valorBRL, 0);
  if (pequenos.length >= 8 && somaPeq > s.total * 0.15)
    d.push({ icone: 'info', tipo: 'economia', titulo: 'Os pequenos somam', texto: `${pequenos.length} compras abaixo de R$ 30 já dão ${r(somaPeq)} este mês (${Math.round((somaPeq / s.total) * 100)}% do total).` });

  // Combustível: onde você pagou mais barato o litro
  const comb = lista.filter((g) => g.categoria === 'Combustível' && g.litros && g.litros > 0);
  if (comb.length >= 2) {
    const porPosto = new Map<string, number[]>();
    comb.forEach((g) => porPosto.set(g.loja, [...(porPosto.get(g.loja) || []), g.valorBRL / g.litros!]));
    const medias = [...porPosto.entries()].map(([p, l]) => [p, l.reduce((a, b) => a + b, 0) / l.length] as [string, number]).sort((a, b) => a[1] - b[1]);
    if (medias.length >= 2 && medias[medias.length - 1][1] - medias[0][1] > 0.05) {
      const litrosMes = mes.filter((g) => g.categoria === 'Combustível').reduce((a, g) => a + (g.litros || 0), 0) || 40;
      d.push({ icone: 'fogo', tipo: 'economia', titulo: 'Posto mais barato que você usa', texto: `${medias[0][0]} sai ${r(medias[0][1])}/L e ${medias[medias.length - 1][0]} ${r(medias[medias.length - 1][1])}/L. Abastecendo só no mais barato você economiza uns ${r((medias[medias.length - 1][1] - medias[0][1]) * litrosMes)} por mês.` });
    }
  }

  // Fim de semana
  const fds = mes.filter((g) => [0, 6].includes(new Date(g.t).getDay())).reduce((a, g) => a + g.valorBRL, 0);
  if (s.total > 0 && fds / s.total > 0.45) d.push({ icone: 'relogio', tipo: 'info', titulo: 'Fim de semana pesa', texto: `${Math.round((fds / s.total) * 100)}% dos gastos do mês foram no sábado e no domingo.` });

  // Lugar onde mais gasta
  const lojas = mes.reduce<Record<string, number>>((o, g) => ((o[g.loja] = (o[g.loja] || 0) + g.valorBRL), o), {});
  const top = Object.entries(lojas).sort((a, b) => b[1] - a[1])[0];
  if (top && s.total > 0 && top[1] / s.total > 0.25) d.push({ icone: 'info', tipo: 'info', titulo: 'Onde vai o seu dinheiro', texto: `${top[0]} levou ${r(top[1])} este mês (${Math.round((top[1] / s.total) * 100)}%).` });

  if (!d.length) d.push({ icone: 'check', tipo: 'economia', titulo: 'Tudo sob controle', texto: 'Nenhum gasto fora do normal este mês.' });
  return d;
}

// ---------- Postos perto de você (mapa aberto OpenStreetMap) ----------
export interface Posto { id: string; nome: string; bandeira?: string; lat: number; lon: number; dist: number; precoVisto?: number }

const distKm = (a: number, b: number, c: number, d: number) => {
  const R = 6371, rad = Math.PI / 180;
  const x = Math.sin(((c - a) * rad) / 2) ** 2 + Math.cos(a * rad) * Math.cos(c * rad) * Math.sin(((d - b) * rad) / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(x));
};

export const precosVistos = (): Record<string, { preco: number; t: number }> => JSON.parse(localStorage.getItem('precos_postos') || '{}');
export function anotarPreco(posto: string, preco: number) {
  const p = precosVistos();
  p[posto] = { preco, t: Date.now() };
  localStorage.setItem('precos_postos', JSON.stringify(p));
}

export async function postosPerto(lat: number, lon: number, raioM = 5000): Promise<Posto[]> {
  const q = `[out:json][timeout:20];(node["amenity"="fuel"](around:${raioM},${lat},${lon});way["amenity"="fuel"](around:${raioM},${lat},${lon}););out center 60;`;
  let d: { elements: { id: number; lat?: number; lon?: number; center?: { lat: number; lon: number }; tags?: Record<string, string> }[] } | null = null;
  for (const srv of ['https://overpass-api.de/api/interpreter', 'https://overpass.private.coffee/api/interpreter', 'https://maps.mail.ru/osm/tools/overpass/api/interpreter', 'https://overpass.kumi.systems/api/interpreter']) {
    try {
      const ctl = new AbortController(); const tm = setTimeout(() => ctl.abort(), 12000);
      const r = await fetch(srv, { method: 'POST', body: 'data=' + encodeURIComponent(q), headers: { 'content-type': 'application/x-www-form-urlencoded' }, signal: ctl.signal }).finally(() => clearTimeout(tm));
      if (r.ok) { d = await r.json(); break; }
    } catch { /* próximo */ }
  }
  if (!d) throw new Error('Mapa de postos fora do ar agora');
  const vistos = precosVistos();
  return d.elements
    .map((e) => {
      const la = e.lat ?? e.center!.lat, lo = e.lon ?? e.center!.lon;
      const nome = e.tags?.name || e.tags?.brand || 'Posto';
      const chave = nome.toUpperCase();
      return { id: String(e.id), nome, bandeira: e.tags?.brand, lat: la, lon: lo, dist: distKm(lat, lon, la, lo), precoVisto: vistos[chave]?.preco };
    })
    .sort((a, b) => (a.precoVisto && b.precoVisto ? a.precoVisto - b.precoVisto : a.dist - b.dist));
}
