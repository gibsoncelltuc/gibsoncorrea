import { useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, Folha, toast } from './comuns';
import { diagnosticar, checarLink, type Diagnostico, type Checagem } from '../core/privacidade';

type Link = { n: string; u: string; d?: string };
const GRUPOS: { titulo: string; itens: Link[] }[] = [
  { titulo: 'Redes sociais', itens: [
    { n: 'X (Twitter)', u: 'https://x.com' }, { n: 'Instagram', u: 'https://www.instagram.com' }, { n: 'TikTok', u: 'https://www.tiktok.com' },
    { n: 'Telegram', u: 'https://web.telegram.org' }, { n: 'YouTube', u: 'https://www.youtube.com' }, { n: 'Discord', u: 'https://discord.com/app' },
    { n: 'WhatsApp', u: 'https://web.whatsapp.com' }, { n: 'Facebook', u: 'https://www.facebook.com' },
  ] },
  { titulo: 'Web3 e memecoins', itens: [
    { n: 'Jupiter', u: 'https://jup.ag', d: 'trocar' }, { n: 'DexScreener', u: 'https://dexscreener.com/solana', d: 'gráficos' },
    { n: 'pump.fun', u: 'https://pump.fun', d: 'lançamentos' }, { n: 'Raydium', u: 'https://raydium.io', d: 'pools' },
    { n: 'Meteora', u: 'https://app.meteora.ag', d: 'pools' }, { n: 'Birdeye', u: 'https://birdeye.so', d: 'análise' },
    { n: 'RugCheck', u: 'https://rugcheck.xyz', d: 'segurança' }, { n: 'Solscan', u: 'https://solscan.io', d: 'rede' },
  ] },
  { titulo: 'Privacidade de verdade', itens: [
    { n: 'Tor Browser', u: 'https://www.torproject.org/download/', d: 'navegador anônimo' }, { n: 'Orbot', u: 'https://orbot.app', d: 'Tor no celular inteiro' },
    { n: 'Mullvad VPN', u: 'https://mullvad.net', d: 'VPN sem cadastro' }, { n: 'Proton VPN', u: 'https://protonvpn.com', d: 'tem plano grátis' },
    { n: 'Brave', u: 'https://brave.com/download/', d: 'navegador Web3' }, { n: 'Teste de vazamento', u: 'https://browserleaks.com/webrtc', d: 'conferir' },
  ] },
];

const NIVEL = { ok: { cor: 'var(--verde)', t: 'Seguro' }, atencao: { cor: 'var(--ouro)', t: 'Cuidado' }, perigo: { cor: 'var(--vermelho)', t: 'PERIGO' } } as const;

export function Privacidade() {
  const { voltar } = useApp();
  const [d, setD] = useState<Diagnostico | null>(null);
  const [testando, setTestando] = useState(false);
  const [url, setUrl] = useState('');
  const [chk, setChk] = useState<Checagem | null>(null);
  const [guia, setGuia] = useState<'' | 'vpn' | 'dns' | 'tor'>('');

  const testar = async () => {
    setTestando(true);
    try { setD(await diagnosticar()); } catch { toast('Sem internet para testar agora'); }
    setTestando(false);
  };
  const abrirSite = (u: string, forcar = false) => {
    const c = checarLink(u);
    if (c.nivel === 'perigo' && !forcar) { setChk(c); return; }
    window.open(c.url, '_blank', 'noopener,noreferrer');
  };
  const ir = () => { if (!url.trim()) return; const c = checarLink(url); setChk(c); if (c.nivel !== 'perigo') window.open(c.url, '_blank', 'noopener,noreferrer'); };

  return (
    <div className="tela sem-menu">
      <Topo titulo="Navegador e privacidade" voltar={voltar} />

      <div className="cartao">
        <div style={{ display: 'flex', gap: 8 }}>
          <input className="entrada" style={{ flex: 1 }} value={url} onChange={(e) => { setUrl(e.target.value); setChk(null); }} onKeyDown={(e) => e.key === 'Enter' && ir()} placeholder="Digite um site (ex.: jup.ag)" autoCapitalize="none" autoCorrect="off" inputMode="url" />
          <button className="botao" style={{ width: 'auto', padding: '0 16px' }} onClick={ir} aria-label="Abrir"><Icone n="busca" t={20} /></button>
        </div>
        <div className="pequeno suave" style={{ marginTop: 6 }}>Todo link passa pelo detector de golpe antes de abrir.</div>
        {chk && (
          <div style={{ marginTop: 10, padding: 12, borderRadius: 12, border: `1px solid ${NIVEL[chk.nivel].cor}`, background: 'var(--fundo)' }}>
            <b style={{ color: NIVEL[chk.nivel].cor }}>{NIVEL[chk.nivel].t}: {chk.dominio || 'endereço'}</b>
            <div className="pequeno" style={{ marginTop: 4 }}>{chk.motivo}</div>
            {chk.nivel === 'perigo' && chk.dominio && <button className="pequeno suave" style={{ marginTop: 8, textDecoration: 'underline' }} onClick={() => abrirSite(chk.url, true)}>Abrir mesmo assim (não recomendado)</button>}
          </div>
        )}
      </div>

      {GRUPOS.map((g) => (
        <div key={g.titulo}>
          <h2>{g.titulo}</h2>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8, marginBottom: 12 }}>
            {g.itens.map((l) => (
              <button key={l.u} className="cartao" style={{ margin: 0, padding: '12px 14px', textAlign: 'left', display: 'flex', alignItems: 'center', gap: 10 }} onClick={() => abrirSite(l.u)}>
                <div style={{ flex: 1, minWidth: 0 }}><b style={{ display: 'block' }}>{l.n}</b>{l.d && <span className="pequeno suave">{l.d}</span>}</div>
                <Icone n="externo" t={16} />
              </button>
            ))}
          </div>
        </div>
      ))}

      <h2>Raio-X da sua privacidade</h2>
      <div className="cartao">
        {!d && <p className="pequeno suave" style={{ marginTop: 0 }}>Mostra o que qualquer site enxerga de você agora: IP, país, provedor e vazamentos. Use para conferir se a sua VPN está funcionando.</p>}
        {d && (
          <>
            <div style={{ display: 'flex', alignItems: 'center', gap: 14, marginBottom: 10 }}>
              <div style={{ width: 64, height: 64, borderRadius: 32, display: 'grid', placeItems: 'center', fontSize: 22, fontWeight: 800, border: `3px solid ${d.nota >= 80 ? 'var(--verde)' : d.nota >= 50 ? 'var(--ouro)' : 'var(--vermelho)'}` }}>{d.nota}</div>
              <div><b>{d.nota >= 80 ? 'Bem protegido' : d.nota >= 50 ? 'Parcialmente exposto' : 'Exposto'}</b><div className="pequeno suave">nota de 0 a 100</div></div>
            </div>
            <div className="linha-info"><span className="suave">IP que os sites veem</span><b>{d.ip.ip}</b></div>
            <div className="linha-info"><span className="suave">Local</span><b>{d.ip.cidade}, {d.ip.pais}</b></div>
            {d.ip.provedor && <div className="linha-info"><span className="suave">Provedor</span><b>{d.ip.provedor}</b></div>}
            <div className="linha-info"><span className="suave">WebRTC</span><b className={d.vazaWebRTC ? 'vermelho' : 'verde'}>{d.vazaWebRTC ? 'vazando ' + d.webrtc.join(', ') : 'sem vazamento'}</b></div>
            <div className="linha-info"><span className="suave">Fuso do aparelho</span><b className={d.fusoBate ? '' : 'vermelho'}>{d.fusoAparelho}</b></div>
            <ul className="pequeno" style={{ paddingLeft: 18, marginBottom: 0 }}>{d.dicas.map((x) => <li key={x} style={{ marginBottom: 4 }}>{x}</li>)}</ul>
          </>
        )}
        <button className="botao" style={{ marginTop: 12 }} disabled={testando} onClick={testar}>{testando ? <><span className="carregando" /> Testando…</> : d ? 'Testar de novo' : 'Testar agora'}</button>
      </div>

      <h2>Esconder o IP e a localização</h2>
      <div className="cartao destaque pequeno">
        <b>A verdade, sem enrolação:</b> nenhum aplicativo de navegador (como o Vortyx) consegue virar VPN ou Tor. O sistema do celular não deixa um site mexer na conexão; VPN de verdade precisa de servidores no mundo todo e de um app instalado. Quem promete "VPN dentro do site" ou mente, ou passa seus dados por um servidor desconhecido.
        <br /><br />O jeito certo, que realmente funciona, leva 5 minutos:
      </div>
      <div style={{ display: 'grid', gap: 8, marginBottom: 12 }}>
        <button className="cartao" style={{ margin: 0, textAlign: 'left' }} onClick={() => setGuia('vpn')}><b>1. VPN com troca automática de IP</b><div className="pequeno suave">Mullvad ou Proton: esconde IP e país</div></button>
        <button className="cartao" style={{ margin: 0, textAlign: 'left' }} onClick={() => setGuia('dns')}><b>2. DNS privado (grátis, sem app)</b><div className="pequeno suave">Sua operadora para de ver os sites que você abre</div></button>
        <button className="cartao" style={{ margin: 0, textAlign: 'left' }} onClick={() => setGuia('tor')}><b>3. Tor para anonimato máximo</b><div className="pequeno suave">Tor Browser ou Orbot: IP muda a cada site</div></button>
      </div>

      <Folha aberta={guia === 'vpn'} fechar={() => setGuia('')} titulo="VPN que troca o IP sozinha">
        <ol className="pequeno" style={{ paddingLeft: 18, lineHeight: 1.6 }}>
          <li>Instale <b>Mullvad VPN</b> (não pede e-mail, aceita pagar em cripto) ou <b>Proton VPN</b> (tem plano grátis).</li>
          <li>Ligue <b>"VPN sempre ativa"</b> e <b>"Bloquear conexões sem VPN"</b> no Android (Configurações → Rede → VPN → engrenagem). Assim nada vaza se a VPN cair.</li>
          <li>Troca automática de IP: no Mullvad, ative <b>"Rotação de chave/servidor"</b> ou use <b>Multihop</b> (passa por 2 países). No Proton, use <b>Secure Core</b>.</li>
          <li>Volte aqui e toque em <b>Testar agora</b>: o país precisa sair do Brasil e o WebRTC aparecer "sem vazamento".</li>
        </ol>
        <a className="botao" style={{ textDecoration: 'none' }} href="https://mullvad.net/pt/download" target="_blank" rel="noreferrer">Baixar Mullvad</a>
        <a className="botao secundario" style={{ textDecoration: 'none', marginTop: 8 }} href="https://protonvpn.com/download" target="_blank" rel="noreferrer">Baixar Proton VPN</a>
      </Folha>
      <Folha aberta={guia === 'dns'} fechar={() => setGuia('')} titulo="DNS privado no Android">
        <ol className="pequeno" style={{ paddingLeft: 18, lineHeight: 1.6 }}>
          <li>Abra <b>Configurações → Rede e internet → DNS privado</b> (em alguns aparelhos: Conexões → Mais configurações).</li>
          <li>Escolha <b>"Nome do host do provedor"</b> e cole um destes:</li>
        </ol>
        {['dns.mullvad.net', 'one.one.one.one', 'dns.adguard-dns.com'].map((h) => (
          <button key={h} className="cartao" style={{ margin: '0 0 8px', width: '100%', textAlign: 'left', display: 'flex', justifyContent: 'space-between' }} onClick={() => navigator.clipboard?.writeText(h).then(() => toast('Copiado: ' + h))}>
            <b>{h}</b><Icone n="copiar" t={18} />
          </button>
        ))}
        <p className="pequeno suave">O AdGuard ainda bloqueia anúncios e rastreadores no celular inteiro. DNS privado não esconde o IP: para isso use a VPN.</p>
      </Folha>
      <Folha aberta={guia === 'tor'} fechar={() => setGuia('')} titulo="Tor: o mais anônimo que existe">
        <ul className="pequeno" style={{ paddingLeft: 18, lineHeight: 1.6 }}>
          <li><b>Tor Browser</b>: navegador que passa por 3 computadores voluntários; cada site vê um IP diferente, que muda sozinho.</li>
          <li><b>Orbot</b>: coloca o celular inteiro (ou só apps escolhidos) no Tor.</li>
          <li>É mais lento. Não use para operar memecoin com pressa; use para pesquisar e conversar.</li>
          <li>Corretoras grandes bloqueiam Tor e VPN em alguns países; use dentro das regras delas.</li>
        </ul>
        <a className="botao" style={{ textDecoration: 'none' }} href="https://www.torproject.org/download/" target="_blank" rel="noreferrer">Baixar Tor Browser</a>
        <a className="botao secundario" style={{ textDecoration: 'none', marginTop: 8 }} href="https://orbot.app/download/" target="_blank" rel="noreferrer">Baixar Orbot</a>
      </Folha>
      <p className="pequeno suave">Privacidade é direito seu. Ela não muda as obrigações de imposto: lucro com cripto continua tendo que ser declarado à Receita.</p>
    </div>
  );
}
