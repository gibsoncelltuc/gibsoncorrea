// Redes e moedas que o app entende
export type RedeId = 'btc' | 'eth' | 'bsc' | 'polygon' | 'base' | 'sol';

export interface Rede {
  id: RedeId;
  nome: string;
  cor: string;
  rpc?: string;
  chainId?: number;
  explorador: string; // + /tx/<hash>
  taxaAprox: string;
}

export const REDES: Record<RedeId, Rede> = {
  btc: { id: 'btc', nome: 'Bitcoin', cor: '#F7931A', explorador: 'https://mempool.space', taxaAprox: 'taxa média' },
  eth: { id: 'eth', nome: 'Ethereum', cor: '#627EEA', rpc: 'https://ethereum-rpc.publicnode.com', chainId: 1, explorador: 'https://etherscan.io', taxaAprox: 'taxa alta' },
  bsc: { id: 'bsc', nome: 'BNB Chain', cor: '#F3BA2F', rpc: 'https://bsc-rpc.publicnode.com', chainId: 56, explorador: 'https://bscscan.com', taxaAprox: 'taxa baixa' },
  polygon: { id: 'polygon', nome: 'Polygon', cor: '#8247E5', rpc: 'https://polygon-bor-rpc.publicnode.com', chainId: 137, explorador: 'https://polygonscan.com', taxaAprox: 'taxa baixa' },
  base: { id: 'base', nome: 'Base', cor: '#0052FF', rpc: 'https://base-rpc.publicnode.com', chainId: 8453, explorador: 'https://basescan.org', taxaAprox: 'taxa baixa' },
  sol: { id: 'sol', nome: 'Solana', cor: '#9945FF', rpc: 'https://solana-rpc.publicnode.com', explorador: 'https://solscan.io', taxaAprox: 'taxa quase zero' },
};

export const SOL_RPC_RESERVA = 'https://api.mainnet-beta.solana.com';

export interface Moeda {
  chave: string; // único: rede:símbolo ou rede:mint
  rede: RedeId;
  simbolo: string;
  nome: string;
  decimais: number;
  contrato?: string; // ERC-20 ou mint SPL; vazio = moeda nativa
  gecko?: string; // id no CoinGecko para preço
  icone?: string;
}


export const MOEDAS: Moeda[] = [
  { chave: 'btc:BTC', rede: 'btc', simbolo: 'BTC', nome: 'Bitcoin', decimais: 8, gecko: 'bitcoin' },
  { chave: 'eth:ETH', rede: 'eth', simbolo: 'ETH', nome: 'Ethereum', decimais: 18, gecko: 'ethereum' },
  { chave: 'sol:SOL', rede: 'sol', simbolo: 'SOL', nome: 'Solana', decimais: 9, gecko: 'solana' },
  { chave: 'sol:USDT', rede: 'sol', simbolo: 'USDT', nome: 'Dólar digital (Tether)', decimais: 6, contrato: 'Es9vMFrzaCERmJfrF4H2FYD4KCoNkY11McCe8BenwNYB', gecko: 'tether' },
  { chave: 'sol:USDC', rede: 'sol', simbolo: 'USDC', nome: 'Dólar digital (USDC)', decimais: 6, contrato: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', gecko: 'usd-coin' },
  { chave: 'eth:USDT', rede: 'eth', simbolo: 'USDT', nome: 'Dólar digital (Tether)', decimais: 6, contrato: '0xdAC17F958D2ee523a2206206994597C13D831ec7', gecko: 'tether' },
  { chave: 'eth:USDC', rede: 'eth', simbolo: 'USDC', nome: 'Dólar digital (USDC)', decimais: 6, contrato: '0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48', gecko: 'usd-coin' },
  { chave: 'bsc:BNB', rede: 'bsc', simbolo: 'BNB', nome: 'BNB', decimais: 18, gecko: 'binancecoin' },
  { chave: 'bsc:USDT', rede: 'bsc', simbolo: 'USDT', nome: 'Dólar digital (Tether)', decimais: 18, contrato: '0x55d398326f99059fF775485246999027B3197955', gecko: 'tether' },
  { chave: 'bsc:USDC', rede: 'bsc', simbolo: 'USDC', nome: 'Dólar digital (USDC)', decimais: 18, contrato: '0x8AC76a51cc950d9822D68b83fE1Ad97B32Cd580d', gecko: 'usd-coin' },
  { chave: 'polygon:POL', rede: 'polygon', simbolo: 'POL', nome: 'Polygon', decimais: 18, gecko: 'polygon-ecosystem-token' },
  { chave: 'polygon:USDT', rede: 'polygon', simbolo: 'USDT', nome: 'Dólar digital (Tether)', decimais: 6, contrato: '0xc2132D05D31c914a87C6611C10748AEb04B58e8F', gecko: 'tether' },
  { chave: 'polygon:USDC', rede: 'polygon', simbolo: 'USDC', nome: 'Dólar digital (USDC)', decimais: 6, contrato: '0x3c499c542cEF5E3811e1192ce70d8cC03d5c3359', gecko: 'usd-coin' },
  { chave: 'base:ETH', rede: 'base', simbolo: 'ETH', nome: 'Ethereum (Base)', decimais: 18, gecko: 'ethereum' },
  { chave: 'base:USDC', rede: 'base', simbolo: 'USDC', nome: 'Dólar digital (USDC)', decimais: 6, contrato: '0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913', gecko: 'usd-coin' },
];

export const SOL_MINT = 'So11111111111111111111111111111111111111112';
export const USDC_SOL = 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v';

export function enderecoDaRede(rede: RedeId, e: { btc: string; evm: string; sol: string }) {
  return rede === 'btc' ? e.btc : rede === 'sol' ? e.sol : e.evm;
}

// Conversão segura entre texto decimal e inteiro (sem erro de arredondamento)
export function paraUnidades(valor: string, decimais: number): bigint {
  const v = valor.replace(',', '.').trim();
  if (!/^\d*\.?\d*$/.test(v) || v === '' || v === '.') throw new Error('Valor inválido');
  const [i, f = ''] = v.split('.');
  const frac = (f + '0'.repeat(decimais)).slice(0, decimais);
  return BigInt(i || '0') * 10n ** BigInt(decimais) + BigInt(frac || '0');
}

export function deUnidades(u: bigint, decimais: number): number {
  const neg = u < 0n;
  const a = neg ? -u : u;
  const base = 10n ** BigInt(decimais);
  const n = Number(a / base) + Number(a % base) / Number(base);
  return neg ? -n : n;
}

export function textoUnidades(u: bigint, decimais: number): string {
  const base = 10n ** BigInt(decimais);
  const i = u / base;
  const f = (u % base).toString().padStart(decimais, '0').replace(/0+$/, '');
  return f ? `${i}.${f}` : `${i}`;
}
