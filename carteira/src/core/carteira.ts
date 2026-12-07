// Junta saldos de todas as redes + preços
import { MOEDAS, type Moeda, deUnidades } from './redes';
import { saldoBtc } from './btc';
import { saldoEvm } from './evm';
import { saldoSol, tokensSol, infoMints } from './sol';
import { precos } from './mercado';

export interface Enderecos { btc: string; evm: `0x${string}`; sol: string }

export interface Posicao {
  moeda: Moeda;
  quantidade: bigint;
  qtd: number;
  precoBRL: number;
  valorBRL: number;
  variacao?: number;
  erro?: boolean;
}

const BRL_POR_USD_PADRAO = 5.5;

export async function carregarPosicoes(e: Enderecos): Promise<{ lista: Posicao[]; dolar: number; falhas: number }> {
  let falhas = 0;
  const saldos = await Promise.all(
    MOEDAS.map(async (m) => {
      try {
        if (m.rede === 'btc') return await saldoBtc(e.btc);
        if (m.rede === 'sol') {
          if (!m.contrato) return await saldoSol(e.sol);
          return null; // tokens SPL vêm da lista abaixo
        }
        return await saldoEvm(e.evm, m);
      } catch {
        falhas++;
        return -1n;
      }
    }),
  );

  // Tokens Solana (USDT, USDC, memecoins, qualquer token)
  let spl: Awaited<ReturnType<typeof tokensSol>> = [];
  try {
    spl = await tokensSol(e.sol);
  } catch {
    falhas++;
  }
  const conhecidas = new Map(MOEDAS.filter((m) => m.rede === 'sol' && m.contrato).map((m) => [m.contrato!, m]));
  const desconhecidos = spl.filter((t) => !conhecidas.has(t.mint)).map((t) => t.mint);
  const infos = await infoMints(desconhecidos).catch(() => []);
  const infoMap = new Map(infos.map((i) => [i.id, i]));

  const ids = MOEDAS.map((m) => m.gecko!).filter(Boolean);
  let p: Awaited<ReturnType<typeof precos>> = {};
  try {
    p = await precos([...ids, 'tether']);
  } catch {
    falhas++;
  }
  const dolar = p.tether?.brl || BRL_POR_USD_PADRAO;

  const lista: Posicao[] = [];
  MOEDAS.forEach((m, i) => {
    let q = saldos[i];
    if (q === null) {
      const t = spl.find((s) => s.mint === m.contrato);
      q = t ? t.quantidade : 0n;
    }
    const erro = q === -1n;
    const quantidade = erro ? 0n : q;
    const preco = p[m.gecko!]?.brl ?? 0;
    const qtd = deUnidades(quantidade, m.decimais);
    lista.push({ moeda: m, quantidade, qtd, precoBRL: preco, valorBRL: qtd * preco, variacao: p[m.gecko!]?.brl_24h_change, erro });
  });

  for (const t of spl) {
    if (conhecidas.has(t.mint)) continue;
    const inf = infoMap.get(t.mint);
    const m: Moeda = {
      chave: 'sol:' + t.mint, rede: 'sol', simbolo: inf?.symbol || t.mint.slice(0, 4), nome: inf?.name || 'Token desconhecido',
      decimais: t.decimais, contrato: t.mint, icone: inf?.icon,
    };
    const qtd = deUnidades(t.quantidade, t.decimais);
    const preco = (inf?.usdPrice ?? 0) * dolar;
    lista.push({ moeda: m, quantidade: t.quantidade, qtd, precoBRL: preco, valorBRL: qtd * preco, variacao: inf?.stats24h?.priceChange });
  }

  return { lista, dolar, falhas };
}

// ---------- Atividade (registro local do que foi feito no app) ----------
export interface Atividade { t: number; tipo: 'enviou' | 'trocou' | 'ordem' | 'cancelou'; texto: string; rede: string; hash: string }

export function atividades(): Atividade[] {
  return JSON.parse(localStorage.getItem('atividade') || '[]');
}
export function registrar(a: Omit<Atividade, 't'>) {
  const l = [{ ...a, t: Date.now() }, ...atividades()].slice(0, 200);
  localStorage.setItem('atividade', JSON.stringify(l));
}

// ---------- Contatos ----------
export interface Contato { nome: string; rede: string; endereco: string }
export const contatos = (): Contato[] => JSON.parse(localStorage.getItem('contatos') || '[]');
export const salvarContatos = (l: Contato[]) => localStorage.setItem('contatos', JSON.stringify(l));

// ---------- Alertas de preço ----------
export interface Alerta { id: string; gecko: string; nome: string; acima: boolean; preco: number }
export const alertas = (): Alerta[] => JSON.parse(localStorage.getItem('alertas') || '[]');
export const salvarAlertas = (l: Alerta[]) => localStorage.setItem('alertas', JSON.stringify(l));
