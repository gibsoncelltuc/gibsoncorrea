import { useEffect, useState } from 'react';
import { useApp } from './contexto';
import { Icone, Topo, toast, copiar, Interruptor, Folha } from './comuns';
import { campanha, perfis, vencidos, quando, telegramTestar, telegramPostar, telegramAjustar, telegramFixar, discordPostar, abrirNaRede, ESTADO_DIV, type EstadoDiv, type Post } from '../core/divulgacao';
import { chaveNostr, assinar, publicar } from '../core/comunidade';

const CHAVE = 'divulga_estado';
const ler = (): EstadoDiv => { try { const d = JSON.parse(localStorage.getItem(CHAVE) || '{}'); return { ...ESTADO_DIV, ...d, marca: { ...ESTADO_DIV.marca, ...(d.marca || {}) } }; } catch { return ESTADO_DIV; } };
const data = (t: number) => new Date(t).toLocaleString('pt-BR', { weekday: 'short', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' });
const FASE = { aquecimento: 'Aquecimento', 'lançamento': 'Dia do lançamento', depois: 'Depois' } as const;

// posta um item em todas as redes ligadas; devolve as redes em que deu certo
async function postarEmTudo(p: Post, e: EstadoDiv, priv: Uint8Array): Promise<Record<string, number>> {
  const ok: Record<string, number> = {};
  const feito = (r: string) => !!e.feitos[p.id]?.[r];
  if (e.tgToken && e.tgCanal && !feito('telegram')) try { const m = await telegramPostar(e.tgToken, e.tgCanal, p.longo); if (p.id === 'l1') await telegramFixar(e.tgToken, e.tgCanal, m.message_id).catch(() => {}); ok.telegram = Date.now(); } catch (x) { toast('Telegram: ' + (x as Error).message.slice(0, 80)); }
  if (e.discord && !feito('discord')) try { await discordPostar(e.discord, p.longo); ok.discord = Date.now(); } catch (x) { toast('Discord: ' + (x as Error).message.slice(0, 80)); }
  if (e.nostr && !feito('nostr')) { const k = chaveNostr(priv); if (await publicar(assinar(k.priv, 1, p.longo + '\n\n#vortyx #solana #memecoin', [['t', 'vortyx'], ['t', 'solana'], ['t', 'memecoin'], ['client', 'Vortyx']]))) ok.nostr = Date.now(); }
  return ok;
}

export function Divulgar() {
  const { voltar, chaves } = useApp();
  const [e, setE] = useState<EstadoDiv>(ler);
  const [aba, setAba] = useState<'campanha' | 'perfis' | 'conexoes'>('campanha');
  const [ver, setVer] = useState<Post | null>(null);
  const [ocupado, setOcupado] = useState('');
  const mudar = (d: Partial<EstadoDiv>) => setE((a) => { const n = { ...a, ...d }; localStorage.setItem(CHAVE, JSON.stringify(n)); return n; });
  const posts = campanha(e.marca), pf = perfis(e.marca);
  const ligadas = [e.tgToken && e.tgCanal ? 'Telegram' : '', e.discord ? 'Discord' : '', e.nostr ? 'Nostr' : ''].filter(Boolean);
  const marcar = (id: string, ok: Record<string, number>) => { if (Object.keys(ok).length) mudar({ feitos: { ...ler().feitos, [id]: { ...(ler().feitos[id] || {}), ...ok } } }); };

  // piloto automático: com o app aberto, posta o que venceu (para rodar com o app fechado, use o servidor)
  useEffect(() => {
    if (!e.auto || !e.lancamento) return;
    const rodar = async () => {
      const at = ler();
      const pend = new Set<Post>();
      for (const r of ['telegram', 'discord', 'nostr']) for (const p of vencidos(campanha(at.marca), at, r)) pend.add(p);
      for (const p of pend) { const ok = await postarEmTudo(p, at, chaves.sol.priv); marcar(p.id, ok); if (Object.keys(ok).length) toast(`Publicado: ${p.titulo}`); }
    };
    rodar(); const t = setInterval(rodar, 60000); return () => clearInterval(t);
  }, [e.auto, e.lancamento, e.tgToken, e.tgCanal, e.discord, e.nostr]);

  const agora = async (p: Post) => { setOcupado(p.id); const ok = await postarEmTudo(p, { ...e, feitos: {} }, chaves.sol.priv); marcar(p.id, ok); setOcupado(''); toast(Object.keys(ok).length ? 'Publicado em: ' + Object.keys(ok).join(', ') : 'Nada publicado. Ligue uma rede em Conexões.'); };
  const testarTg = async () => { setOcupado('tg'); try { const r = await telegramTestar(e.tgToken.trim()); toast('Robô @' + r.username + ' conectado'); if (!e.marca.robo) mudar({ marca: { ...e.marca, robo: '@' + r.username } }); } catch (x) { toast('Token recusado: ' + (x as Error).message); } setOcupado(''); };
  const ajustarTg = async () => { setOcupado('aj'); try { await telegramAjustar(e.tgToken, e.tgCanal, pf.find((x) => x.id === 'telegram')!); toast('Nome e descrição do canal atualizados'); } catch (x) { toast('Não deu: ' + (x as Error).message.slice(0, 90)); } setOcupado(''); };

  return (
    <div className="tela sem-menu">
      <Topo titulo="Divulgação" voltar={voltar} />
      <div className="chips">
        {([['campanha', 'Campanha'], ['perfis', 'Perfis prontos'], ['conexoes', 'Conexões']] as const).map(([k, n]) => <button key={k} className={'chip' + (aba === k ? ' ativo' : '')} onClick={() => setAba(k)}>{n}</button>)}
      </div>

      {aba === 'campanha' && <>
        <div className="cartao">
          <div className="linha-info"><span>Dia do lançamento</span><input type="date" className="entrada" style={{ width: 170, margin: 0 }} value={e.lancamento} onChange={(x) => mudar({ lancamento: x.target.value })} /></div>
          <div className="linha-info"><span>Piloto automático<div className="pequeno suave">{ligadas.length ? 'posta em: ' + ligadas.join(', ') : 'ligue uma rede em Conexões'}</div></span><Interruptor ligado={e.auto} mudar={(v) => { if (v && !e.lancamento) return toast('Escolha o dia do lançamento'); mudar({ auto: v }); }} /></div>
          <div className="pequeno suave" style={{ marginTop: 8 }}>{posts.length} posts prontos: 7 dias de aquecimento, o dia do lançamento e 14 dias depois. No automático o app posta na hora marcada enquanto estiver aberto. Para postar com o celular desligado, rode o servidor (Conexões).</div>
        </div>
        {(['aquecimento', 'lançamento', 'depois'] as const).map((f) => <div key={f}>
          <h2>{FASE[f]}</h2>
          {posts.filter((p) => p.fase === f).map((p) => { const ft = Object.keys(e.feitos[p.id] || {}); return (
            <button key={p.id} className="cartao" style={{ display: 'block', width: '100%', textAlign: 'left', margin: '0 0 8px' }} onClick={() => setVer(p)}>
              <div style={{ display: 'flex', justifyContent: 'space-between', gap: 8 }}><b>{p.titulo}</b><span className="pequeno suave" style={{ whiteSpace: 'nowrap' }}>{e.lancamento ? data(quando(p, e.lancamento)) : `dia ${p.dia > 0 ? '+' : ''}${p.dia}, ${p.hora}h`}</span></div>
              <div className="pequeno suave" style={{ marginTop: 4 }}>{p.curto.slice(0, 110)}…</div>
              {ft.length > 0 && <div className="pequeno" style={{ marginTop: 4, color: 'var(--verde)' }}>✓ publicado em {ft.join(', ')}</div>}
            </button>); })}
        </div>)}
      </>}

      {aba === 'perfis' && <>
        <div className="cartao">
          <div className="pequeno suave" style={{ marginBottom: 8 }}>Nome e @ usados em todos os perfis e posts:</div>
          <input className="entrada" value={e.marca.nome} onChange={(x) => mudar({ marca: { ...e.marca, nome: x.target.value } })} placeholder="Nome da marca" />
          <input className="entrada" style={{ marginTop: 8 }} value={e.marca.usuario} onChange={(x) => mudar({ marca: { ...e.marca, usuario: x.target.value.replace(/[^A-Za-z0-9_.]/g, '') } })} placeholder="usuário (sem @)" />
          <input className="entrada" style={{ marginTop: 8 }} value={e.marca.site} onChange={(x) => mudar({ marca: { ...e.marca, site: x.target.value.trim() } })} placeholder="Link do app" />
        </div>
        {pf.map((p) => (
          <div key={p.id} className="cartao" style={{ margin: '0 0 10px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}><b>{p.rede}</b><a className="pequeno" href={p.criar} target="_blank" rel="noreferrer">Criar conta ↗</a></div>
            <button className="linha-info" style={{ width: '100%', textAlign: 'left' }} onClick={() => copiar(p.nome)}><span className="suave">Nome</span><span>{p.nome}</span></button>
            <button className="linha-info" style={{ width: '100%', textAlign: 'left' }} onClick={() => copiar(p.usuario)}><span className="suave">Usuário</span><span>@{p.usuario}</span></button>
            <button style={{ display: 'block', width: '100%', textAlign: 'left', padding: '9px 0', whiteSpace: 'pre-wrap' }} onClick={() => copiar(p.bio)}><span className="suave pequeno">Bio ({p.bio.length}/{p.limite}) · toque para copiar</span><br />{p.bio}</button>
            <div className="pequeno suave">{p.dica}</div>
          </div>
        ))}
      </>}

      {aba === 'conexoes' && <>
        <div className="cartao">
          <b>Telegram (canal) · posta sozinho</b>
          <div className="pequeno suave" style={{ margin: '6px 0' }}>1. No Telegram, fale com @BotFather, mande /newbot e copie o token. 2. Crie um canal público. 3. Coloque o robô como administrador do canal.</div>
          <input className="entrada" value={e.tgToken} onChange={(x) => mudar({ tgToken: x.target.value.trim() })} placeholder="Token do robô (123456:ABC…)" autoComplete="off" />
          <input className="entrada" style={{ marginTop: 8 }} value={e.tgCanal} onChange={(x) => mudar({ tgCanal: x.target.value.trim() })} placeholder="@seucanal" />
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 8, marginTop: 8 }}>
            <button className="botao secundario" style={{ margin: 0 }} disabled={!e.tgToken || !!ocupado} onClick={testarTg}>{ocupado === 'tg' ? <span className="carregando" /> : 'Testar'}</button>
            <button className="botao secundario" style={{ margin: 0 }} disabled={!e.tgToken || !e.tgCanal || !!ocupado} onClick={ajustarTg}>{ocupado === 'aj' ? <span className="carregando" /> : 'Ajustar canal'}</button>
          </div>
          <div className="pequeno suave" style={{ marginTop: 6 }}>"Ajustar canal" aplica o nome e a descrição prontos. O post do lançamento é fixado sozinho.</div>
        </div>
        <div className="cartao">
          <b>Discord · posta sozinho</b>
          <div className="pequeno suave" style={{ margin: '6px 0' }}>No seu servidor: Editar canal → Integrações → Webhooks → Novo webhook → Copiar URL.</div>
          <input className="entrada" value={e.discord} onChange={(x) => mudar({ discord: x.target.value.trim() })} placeholder="https://discord.com/api/webhooks/…" autoComplete="off" />
        </div>
        <div className="cartao">
          <div className="linha-info"><span><b>Nostr · posta sozinho</b><div className="pequeno suave">rede aberta, já conectada com a sua chave</div></span><Interruptor ligado={e.nostr} mudar={(v) => mudar({ nostr: v })} /></div>
        </div>
        <div className="cartao">
          <b>X (Twitter) · sozinho só pelo servidor</b>
          <div className="pequeno suave" style={{ marginTop: 6 }}>O X só aceita postagem automática com chaves de desenvolvedor (developer.x.com, plano pago por uso) e não aceita chamadas direto do navegador. Com as 4 chaves, o servidor posta sozinho. Sem elas, cada post abre no X já escrito, é só tocar em Postar.</div>
        </div>
        <div className="cartao">
          <b>Instagram, TikTok, YouTube, Facebook</b>
          <div className="pequeno suave" style={{ marginTop: 6 }}>Essas redes só liberam postagem automática para aplicativos aprovados por elas (revisão de semanas e conta empresarial). Aqui o app entrega legenda e roteiro de vídeo prontos e abre a rede para você colar.</div>
        </div>
        <div className="cartao">
          <b>Postar com o celular desligado (servidor 24 h)</b>
          <button className="pequeno" style={{ display: 'block', textAlign: 'left', marginTop: 6, wordBreak: 'break-all', fontFamily: 'monospace' }} onClick={() => copiar(`LANCAMENTO=${e.lancamento || 'AAAA-MM-DD'} TG_TOKEN=${e.tgToken || '<token>'} TG_CANAL=${e.tgCanal || '@seucanal'}${e.discord ? ' DISCORD=' + e.discord : ''} AJUSTAR=1 npx tsx servidor/divulgar.mts`)}>LANCAMENTO={e.lancamento || 'AAAA-MM-DD'} TG_TOKEN=… TG_CANAL={e.tgCanal || '@seucanal'} AJUSTAR=1 npx tsx servidor/divulgar.mts<br /><span className="suave">(toque para copiar o comando completo)</span></button>
        </div>
        <div className="pequeno suave" style={{ padding: '0 4px 20px' }}>O token do robô e o webhook ficam guardados só neste aparelho.</div>
      </>}

      <Folha aberta={!!ver} fechar={() => setVer(null)} titulo={ver?.titulo}>
        {ver && <>
          <div className="pequeno suave">Texto curto (X) · {ver.curto.length} caracteres</div>
          <button className="cartao pequeno" style={{ display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'pre-wrap' }} onClick={() => copiar(ver.curto)}>{ver.curto}</button>
          <div className="pequeno suave">Texto completo (Telegram, Discord, Instagram, Facebook)</div>
          <button className="cartao pequeno" style={{ display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'pre-wrap' }} onClick={() => copiar(ver.longo)}>{ver.longo}</button>
          {ver.video && <><div className="pequeno suave">Roteiro de vídeo (Reels, TikTok, Shorts)</div>
            <button className="cartao pequeno" style={{ display: 'block', width: '100%', textAlign: 'left', whiteSpace: 'pre-wrap' }} onClick={() => copiar(ver.video!)}>{ver.video}</button></>}
          <button className="botao" disabled={!!ocupado} onClick={() => agora(ver)}>{ocupado === ver.id ? <span className="carregando" /> : <><Icone n="compartilhar" t={18} /> Postar agora nas redes ligadas</>}</button>
          <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr 1fr', gap: 8, marginTop: 8 }}>
            {(['x', 'whatsapp', 'facebook', 'instagram', 'tiktok', 'youtube'] as const).map((r) => <a key={r} className="botao secundario" style={{ margin: 0, minHeight: 42, fontSize: 14, textDecoration: 'none' }} href={abrirNaRede(r, r === 'x' ? ver.curto : ver.longo)} target="_blank" rel="noreferrer" onClick={() => { if (r !== 'x' && r !== 'whatsapp') copiar(ver.longo, 'Texto copiado. Cole na rede.'); }}>{r === 'x' ? 'X' : r[0].toUpperCase() + r.slice(1)}</a>)}
          </div>
        </>}
      </Folha>
    </div>
  );
}
