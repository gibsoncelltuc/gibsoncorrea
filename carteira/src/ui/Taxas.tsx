import { useEffect, useState } from 'react';
import { Keypair } from '@solana/web3.js';
import { useApp } from './contexto';
import { Topo, toast, copiar } from './comuns';
import { lerTaxas, validarTaxas, saldoTaxas, abrirContaTaxas, resgatarTaxas, renda, type Taxas as T } from '../core/taxas';

const br = (v: number, d = 2) => v.toLocaleString('pt-BR', { minimumFractionDigits: d, maximumFractionDigits: d });

export function Taxas() {
  const { voltar, chaves, abrir } = useApp();
  const eu = Keypair.fromSeed(chaves.sol.priv);
  const meu = eu.publicKey.toBase58();
  const [cfg, setCfg] = useState<T | null>(null);
  const [saldo, setSaldo] = useState<{ existe: boolean; sol: number } | null>(null);
  const [ocupado, setOcupado] = useState(false);
  const [vol, setVol] = useState(1000);
  const ok = cfg ? validarTaxas(cfg) : null;
  const souDono = ok?.carteira === meu;
  const atualizar = (c: T | null) => { const v = c && validarTaxas(c); if (v) saldoTaxas(v.carteira).then(setSaldo).catch(() => setSaldo(null)); };
  useEffect(() => { lerTaxas().then((c) => { setCfg(c); atualizar(c); }); }, []);
  const acao = async (f: () => Promise<string>, msg: string) => { setOcupado(true); try { await f(); toast(msg); atualizar(cfg); } catch (e) { toast('Não deu: ' + (e as Error).message.slice(0, 100)); } setOcupado(false); };
  const r = renda(vol, cfg?.bps ?? 50);

  return (
    <div className="tela sem-menu">
      <Topo titulo="Ganhar com taxas" voltar={voltar} />
      <div className="cartao">
        <b>Como funciona</b>
        <div className="pequeno suave" style={{ marginTop: 6 }}>Cada troca feita por qualquer pessoa no app paga {br((cfg?.bps ?? 50) / 100, 1)}% de taxa do app, que cai direto na carteira do dono. É o modelo oficial de taxa de integrador da Jupiter, o mesmo dos robôs de Telegram que cobram de 0,5% a 1% por operação. A pessoa assina a troca na carteira dela: o app nunca guarda dinheiro de ninguém.</div>
      </div>
      <div className="cartao">
        <div className="linha-info"><span className="suave">Carteira que recebe</span><span>{ok ? ok.carteira.slice(0, 4) + '…' + ok.carteira.slice(-4) + (souDono ? ' (você)' : '') : 'não configurada'}</span></div>
        <div className="linha-info"><span className="suave">Conta de recebimento</span><span>{!ok ? '-' : saldo ? (saldo.existe ? 'aberta' : 'falta abrir') : '…'}</span></div>
        <div className="linha-info"><span className="suave">Taxas acumuladas</span><span>{saldo?.existe ? br(saldo.sol, 5) + ' SOL' : '-'}</span></div>
        {!ok && <>
          <div className="pequeno suave" style={{ margin: '8px 0' }}>Falta só informar a carteira que recebe. Ela fica no arquivo <b>taxas.json</b> do site. Seu endereço Solana neste aparelho:</div>
          <button className="botao secundario" onClick={() => copiar(meu)} style={{ wordBreak: 'break-all', fontSize: 13 }}>{meu}</button>
        </>}
        {ok && saldo && !saldo.existe && <button className="botao" disabled={ocupado} onClick={() => acao(() => abrirContaTaxas(eu, ok.carteira), 'Conta aberta. As trocas já pagam taxa.')}>{ocupado ? <span className="carregando" /> : 'Abrir conta de recebimento (~0,002 SOL)'}</button>}
        {ok && souDono && saldo?.existe && saldo.sol > 0 && <button className="botao" disabled={ocupado} onClick={() => acao(() => resgatarTaxas(eu), 'Taxas resgatadas para a sua carteira')}>{ocupado ? <span className="carregando" /> : `Resgatar ${br(saldo.sol, 5)} SOL`}</button>}
      </div>
      <div className="cartao">
        <b>Quanto rende</b>
        <div className="pequeno suave" style={{ margin: '6px 0' }}>Volume de trocas dos usuários por dia: US$ {br(vol, 0)}</div>
        <input type="range" min={100} max={100000} step={100} value={vol} onChange={(e) => setVol(+e.target.value)} style={{ width: '100%' }} />
        <div className="linha-info"><span className="suave">Por dia</span><span>US$ {br(r.dia)}</span></div>
        <div className="linha-info"><span className="suave">Por mês</span><span>US$ {br(r.mes)}</span></div>
        <div className="pequeno suave" style={{ marginTop: 6 }}>A renda depende só de gente usando: sem usuários, a taxa rende zero. Por isso a campanha de divulgação vem junto.</div>
      </div>
      <div className="cartao">
        <b>Robô do Telegram</b>
        <div className="pequeno suave" style={{ marginTop: 6 }}>O robô responde /quentes, /novas e /analisar, posta alertas no canal e manda a pessoa comprar pelo app, onde a taxa é cobrada. Ele não guarda chave nem dinheiro de ninguém (um robô que guarda o dinheiro dos usuários vira custodiante e precisa de autorização do Banco Central).</div>
        <div className="pequeno" style={{ marginTop: 8 }}>1. No Telegram, fale com @BotFather e mande /newbot.<br />2. No servidor: <span style={{ fontFamily: 'monospace' }}>TG_TOKEN=… TG_CANAL=@seucanal npx tsx servidor/telegram.mts</span></div>
        <button className="botao secundario" onClick={() => abrir('divulgar')}>Abrir a campanha de divulgação</button>
      </div>
    </div>
  );
}
