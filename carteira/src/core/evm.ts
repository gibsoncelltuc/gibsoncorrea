// Ethereum, BNB Chain, Polygon e Base (mesmo endereço 0x...)
import { createPublicClient, createWalletClient, http, erc20Abi, isAddress, getAddress, type Chain } from 'viem';
import { mainnet, bsc, polygon, base } from 'viem/chains';
import { privateKeyToAccount } from 'viem/accounts';
import { REDES, type Moeda, type RedeId } from './redes';

const CADEIAS: Partial<Record<RedeId, Chain>> = { eth: mainnet, bsc, polygon, base };

function cliente(rede: RedeId) {
  return createPublicClient({ chain: CADEIAS[rede]!, transport: http(REDES[rede].rpc) });
}

export async function saldoEvm(endereco: `0x${string}`, m: Moeda): Promise<bigint> {
  const c = cliente(m.rede);
  if (!m.contrato) return c.getBalance({ address: endereco });
  return c.readContract({ address: m.contrato as `0x${string}`, abi: erc20Abi, functionName: 'balanceOf', args: [endereco] });
}

export async function taxaEvm(m: Moeda, de: `0x${string}`, para: `0x${string}`, valor: bigint): Promise<bigint> {
  const c = cliente(m.rede);
  const fees = await c.estimateFeesPerGas();
  const preco = fees.maxFeePerGas ?? fees.gasPrice ?? 0n;
  let gas: bigint;
  if (!m.contrato) gas = 21000n;
  else {
    try {
      gas = await c.estimateContractGas({ address: m.contrato as `0x${string}`, abi: erc20Abi, functionName: 'transfer', args: [para, valor], account: de });
    } catch {
      gas = 80000n;
    }
  }
  return (gas * preco * 12n) / 10n;
}

export async function enviarEvm(priv: `0x${string}`, m: Moeda, para: string, valor: bigint): Promise<string> {
  const conta = privateKeyToAccount(priv);
  const w = createWalletClient({ account: conta, chain: CADEIAS[m.rede]!, transport: http(REDES[m.rede].rpc) });
  const dest = getAddress(para.trim());
  if (!m.contrato) return w.sendTransaction({ to: dest, value: valor });
  return w.writeContract({ address: m.contrato as `0x${string}`, abi: erc20Abi, functionName: 'transfer', args: [dest, valor] });
}

export async function esperarEvm(rede: RedeId, hash: `0x${string}`) {
  const r = await cliente(rede).waitForTransactionReceipt({ hash, timeout: 120_000 });
  return r.status === 'success';
}

export const enderecoEvmValido = (e: string) => isAddress(e.trim(), { strict: false });
