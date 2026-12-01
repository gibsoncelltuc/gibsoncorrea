#!/usr/bin/env python3
"""Radar de nichos do Roblox: mede oferta x demanda por tema e por subgenero oficial.

Uso:
  python3 radar.py coletar   # varre rankings + buscas e salva dados/snapshot_*.json.gz
  python3 radar.py analisar  # le o snapshot mais recente e escreve RELATORIO_RADAR.md

So usa as APIs publicas do Roblox (apis.roblox.com e games.roblox.com), sem login.
"""
import gzip, json, os, re, sys, time, unicodedata, urllib.parse, urllib.request, urllib.error, statistics, glob
from datetime import datetime, timezone

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(AQUI, 'dados')
SESS = '11111111-1111-1111-1111-111111111111'
PAGINAS = int(os.environ.get('RADAR_PAGINAS', '3'))
PAUSA = float(os.environ.get('RADAR_PAUSA', '0.35'))

sys.path.insert(0, AQUI)
from temas import TEMAS_EN, TEMAS_PT, SEMENTES_EXTRA  # noqa: E402


def http(url, tentativas=7):
    espera = 4
    for _ in range(tentativas):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en-US'})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(espera); espera = min(espera * 2, 90); continue
            return None
        except Exception:
            time.sleep(espera); espera = min(espera * 2, 90)
    return None


def log(*a):
    print(datetime.now().strftime('%H:%M:%S'), *a, flush=True)


def coletar():
    os.makedirs(DADOS, exist_ok=True)
    jogos = {}      # universeId -> dict
    achados = {}    # universeId -> set(sementes)

    def registra(g, semente):
        u = g.get('universeId')
        if not u:
            return
        j = jogos.setdefault(u, {})
        j['id'] = u
        j['nome'] = g.get('name') or j.get('nome')
        j['slug'] = (g.get('canonicalUrlPath') or j.get('slug') or '').split('/')[-1]
        j['online_busca'] = max(g.get('playerCount') or 0, j.get('online_busca', 0))
        j['up'] = g.get('totalUpVotes') or j.get('up', 0)
        j['down'] = g.get('totalDownVotes') or j.get('down', 0)
        achados.setdefault(u, set()).add(semente)

    # 1) rankings oficiais
    tok = ''
    for _ in range(12):
        d = http(f'https://apis.roblox.com/explore-api/v1/get-sorts?sessionId={SESS}&device=computer&country=us'
                 + (f'&sortsPageToken={urllib.parse.quote(tok)}' if tok else ''))
        if not d:
            break
        for s in d.get('sorts', []):
            for g in s.get('games') or []:
                registra(g, 'ranking:' + str(s.get('sortId')))
        tok = d.get('nextSortsPageToken') or ''
        if not tok:
            break
        time.sleep(PAUSA)
    for sid in ('top-earning', 'top-trending', 'up-and-coming', 'top-playing-now', 'top-revisited', 'fun-with-friends', 'top-paid-access', 'top-rated'):
        d = http(f'https://apis.roblox.com/explore-api/v1/get-sort-content?sessionId={SESS}&sortId={sid}&device=computer&country=us')
        for g in (d or {}).get('games') or []:
            registra(g, 'ranking:' + sid)
        time.sleep(PAUSA)
    log('rankings:', len(jogos), 'jogos')

    # 2) buscas por palavra
    sementes = []
    for rot, termos, _rx in TEMAS_EN:
        sementes += [(t, 'en') for t in termos]
    for rot, termos, _rx in TEMAS_PT:
        sementes += [(t, 'pt') for t in termos]
    sementes += [(t, 'x') for t in SEMENTES_EXTRA]
    vistos = set(); fila = []
    for t, l in sementes:
        if t not in vistos:
            vistos.add(t); fila.append((t, l))
    log('buscas a fazer:', len(fila), 'x', PAGINAS, 'paginas')
    for i, (termo, lingua) in enumerate(fila):
        tok = ''
        for p in range(PAGINAS):
            d = http('https://apis.roblox.com/search-api/omni-search?searchQuery=' + urllib.parse.quote(termo)
                     + '&pageToken=' + urllib.parse.quote(tok) + f'&sessionId={SESS}&pageType=all')
            if not d:
                break
            for grp in d.get('searchResults', []):
                for g in grp.get('contents', []):
                    if g.get('contentType', 'Game') == 'Game':
                        registra(g, f'{lingua}:{termo}')
            tok = d.get('nextPageToken') or ''
            time.sleep(PAUSA)
            if not tok:
                break
        if i % 25 == 0:
            log(f'busca {i}/{len(fila)} "{termo}" -> {len(jogos)} jogos')

    # 3) detalhes (genero oficial, criacao, visitas)
    ids = list(jogos)
    log('detalhes de', len(ids), 'jogos')
    for i in range(0, len(ids), 50):
        lote = ids[i:i + 50]
        d = http('https://games.roblox.com/v1/games?universeIds=' + ','.join(map(str, lote)))
        for g in (d or {}).get('data', []):
            j = jogos.get(g['id'])
            if not j:
                continue
            c = g.get('creator') or {}
            j.update(online=g.get('playing') or 0, visitas=g.get('visits') or 0, fav=g.get('favoritedCount') or 0,
                     criado=(g.get('created') or '')[:10], atualizado=(g.get('updated') or '')[:10],
                     g1=g.get('genre_l1') or '', g2=g.get('genre_l2') or '', maxj=g.get('maxPlayers') or 0,
                     criador=c.get('name') or '', tipo=c.get('type') or '', verif=bool(c.get('hasVerifiedBadge')),
                     licenciado=bool(g.get('isOfficiallyLicensed')),
                     desc=(g.get('sourceDescription') or g.get('description') or '')[:400],
                     nome_orig=g.get('sourceName') or '')
        time.sleep(PAUSA)
        if (i // 50) % 20 == 0:
            log(f'detalhes {i}/{len(ids)}')
    for u, j in jogos.items():
        j['sementes'] = sorted(achados.get(u, []))[:12]
        j.setdefault('online', j.get('online_busca', 0))
    quando = datetime.now(timezone.utc).strftime('%Y%m%d_%H%M')
    saida = os.path.join(DADOS, f'snapshot_{quando}.json.gz')
    with gzip.open(saida, 'wt', encoding='utf-8') as f:
        json.dump({'quando_utc': quando, 'jogos': list(jogos.values())}, f, ensure_ascii=False)
    log('salvo', saida, len(jogos), 'jogos')


# ---------------------------------------------------------------- analise
def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s or '') if unicodedata.category(c) != 'Mn').lower()


PT_FORTE = set('''brasil brasileiro brasileira brasileiros brazil brazilian br grau rodograu escola cidade jogo jogos simulador
fazenda futebol lanchonete padaria favela baile roube fuja lendas lenda rodovias rodovia caminh nibus onibus carros rebaixados
rebaixado motos corrida policia exercito bombeiros praia festa morro comunidade quebrada estrada estradas loja mercado
pizzaria barbearia oficina entregador motoboy motorista trem aeroporto pesca pescaria cavalo rodeio igreja folclore terror
historia aventura mundo ilha floresta guerra batalha luta crie construa sobreviva corra pule torre dono chefe familia casas
adivinhe palavras adedonha truco sinuca pipa queimada novo nova atualizado carioca paulista mineiro baiano nordestino sertao
vida cria magnata imperio governo presidente prefeito transporte brasileiras assalto roubo fuga ladrao bandido tiroteio
troca faixas resenha tropa mano cria quebrada pancadao paredao som automotivo arrancada racha borracharia'''.split())
PT_AMBIGUO = set('terror mundo nova novo vida mano torre guerra fuga historia aventura casas simulador mercado familia batalha transporte presidente floresta ilha luta festa pesca loja chefe dono trem estrada'.split())
PT_FRACO = set('do da dos das um uma com para pra meu minha seu sua nao voce que em no na nos nas ao aos'.split())
ES_FORTE = set('''el la los las del y gravedad bobinas juego juegos escuela ciudad con una simulador_de espanol mexico argentina colombia peru
chile espana latino barrio calle pueblo granja tienda carrera futbol casa_de escapa roba construye sobrevive historia_de
vecindad colegio hermanos amigos mundo_de'''.split())
PT_DESC = [' voce ', ' nao ', ' para ', ' com ', ' jogo', ' seu ', ' sua ', ' um ', ' uma ', 'cao ', 'coes ', ' e ', ' os ', ' as ',
           ' de ', 'bem-vindo', 'atualiza', ' novo', ' gratis', ' muito', ' mais ', ' voces', ' aqui', ' entre no ', ' grupo']
EN_DESC = [' the ', ' and ', ' you ', ' your ', ' with ', ' for ', ' to ', ' is ', ' of ', ' in ', ' this ', ' game']


def eh_pt(j):
    toks = [t for t in re.split(r'[^a-z0-9]+', sem_acento((j.get('slug') or '') + ' ' + (j.get('nome_orig') or ''))) if t]
    pt = sum(2 for t in toks if t in PT_FORTE) + sum(1 for t in toks if t in PT_FRACO)
    es = sum(2 for t in toks if t in ES_FORTE)
    d = ' ' + sem_acento(j.get('desc') or '') + ' '
    dpt = sum(1 for w in PT_DESC if w in d); den = sum(1 for w in EN_DESC if w in d)
    if dpt >= 6 and dpt > den + 2:
        return True
    amb = sum(1 for t in toks if t in PT_AMBIGUO)
    pt = pt - amb  # palavras que tambem existem em ingles ou espanhol valem 1, nao 2
    return pt >= 2 and pt > es


def idade_dias(j, hoje):
    try:
        return (hoje - datetime.strptime(j['criado'], '%Y-%m-%d')).days
    except Exception:
        return 99999


def metricas(lista, hoje, piso=50):
    ativos = sorted([j for j in lista if j.get('online', 0) >= piso], key=lambda j: -j['online'])
    ccu = sum(j['online'] for j in ativos)
    if not ativos:
        return None
    novos = [j for j in ativos if idade_dias(j, hoje) <= 120]
    top = ativos[0]
    aprov = [j['up'] / (j['up'] + j['down']) for j in ativos[:10] if (j.get('up', 0) + j.get('down', 0)) >= 50]
    return dict(
        ativos=len(ativos), mil=sum(1 for j in ativos if j['online'] >= 1000), ccu=ccu,
        mediana=int(statistics.median([j['online'] for j in ativos])),
        quinto=(ativos[4]['online'] if len(ativos) >= 5 else 0),
        top1=round(top['online'] / ccu, 2), sem_top1=ccu - top['online'],
        novos=len(novos), novos_ccu=round(sum(j['online'] for j in novos) / ccu, 2),
        novos_500=sum(1 for j in novos if j['online'] >= 500),
        aprov=round(statistics.mean(aprov), 2) if aprov else 0,
        dpc=int((ccu - top['online']) / max(len(ativos) - 1, 1)),
        lider_idade=idade_dias(top, hoje),
        ex=[f"{j['nome'][:34]} ({j['online']}; {j.get('criado','')[2:7]})" for j in ativos[:4]],
        ex_novos=[f"{j['nome'][:34]} ({j['online']}; {j.get('criado','')[2:]})" for j in sorted(novos, key=lambda j: -j['online'])[:3]],
    )


def tabela(linhas, titulo, nota=''):
    out = [f'\n### {titulo}\n']
    if nota:
        out.append(nota + '\n')
    out.append('| Nicho | Jogos ativos | Com 1.000+ | Online total | Por concorrente (sem o líder) | Mediana | 5º colocado | Líder leva | Novos (120 d) | Novos com 500+ | Fatia dos novos | Aprovação | Líderes |')
    out.append('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for rot, m in linhas:
        out.append(f"| {rot} | {m['ativos']} | {m['mil']} | {m['ccu']:,} | {m['dpc']:,} | {m['mediana']:,} | {m['quinto']:,} | {int(m['top1']*100)}% | {m['novos']} | {m['novos_500']} | {int(m['novos_ccu']*100)}% | {int(m['aprov']*100)}% | {'; '.join(m['ex'][:3])} |".replace(',', '.'))
    return '\n'.join(out)


def analisar():
    arqs = sorted(glob.glob(os.path.join(DADOS, 'snapshot_*.json.gz')))
    if not arqs:
        sys.exit('sem snapshot; rode coletar')
    with gzip.open(arqs[-1], 'rt', encoding='utf-8') as f:
        snap = json.load(f)
    jogos = [j for j in snap['jogos'] if j.get('criado')]
    hoje = datetime.strptime(snap['quando_utc'][:8], '%Y%m%d')
    for j in jogos:
        j['pt'] = eh_pt(j)
        j['txt'] = sem_acento((j.get('nome') or '') + ' ' + (j.get('slug') or '').replace('-', ' ') + ' ' + (j.get('nome_orig') or ''))
    pts = [j for j in jogos if j['pt']]
    rel = [f"# Radar de nichos do Roblox\n\nSnapshot: {snap['quando_utc']} UTC. Jogos na amostra: {len(jogos):,}. "
           f"Online somado: {sum(j.get('online',0) for j in jogos):,}. Jogos em português detectados: {len(pts):,} "
           f"(online somado {sum(j.get('online',0) for j in pts):,}).\n".replace(',', '.'),
           "Como ler: **jogos ativos** = jogos do nicho com 50+ jogadores agora (oferta). **Online total** = demanda atendida. "
           "**Mediana** e **5º colocado** mostram se a demanda transborda do líder. **Novos** = criados nos últimos 120 dias; "
           "se eles pegam jogadores, a porta está aberta.\n"]

    def bloco(base, temas, titulo, piso_ccu, piso=50):
        linhas = []
        for rot, _t, rx in temas:
            r = re.compile(rx)
            m = metricas([j for j in base if r.search(j['txt'])], hoje, piso)
            if m and m['ccu'] >= piso_ccu:
                linhas.append((rot, m))
        return linhas

    def por_genero(base, piso_ccu, piso=50):
        grupos = {}
        for j in base:
            if j.get('g2'):
                grupos.setdefault(f"{j['g1']} / {j['g2']}", []).append(j)
        linhas = []
        for k, v in grupos.items():
            m = metricas(v, hoje, piso)
            if m and m['ccu'] >= piso_ccu:
                linhas.append((k, m))
        return linhas

    # INTERNACIONAL
    li = bloco(jogos, TEMAS_EN, 'int', 1500)
    rel.append('\n## Internacional\n')
    rel.append(tabela(sorted(li, key=lambda x: -x[1]['ccu']), 'Temas por demanda total (internacional)'))
    gi = por_genero(jogos, 1500)
    rel.append(tabela(sorted(gi, key=lambda x: -x[1]['ccu']), 'Subgêneros oficiais do Roblox (internacional)'))
    # BRASIL
    lb = bloco(pts, TEMAS_PT, 'br', 60, piso=20)
    rel.append('\n## Brasil (jogos de origem em português)\n')
    rel.append(tabela(sorted(lb, key=lambda x: -x[1]['ccu']), 'Temas por demanda total (Brasil)', 'Piso de jogo ativo aqui: 20 jogadores.'))
    gb = por_genero(pts, 60, piso=20)
    rel.append(tabela(sorted(gb, key=lambda x: -x[1]['ccu']), 'Subgêneros oficiais entre jogos em português', 'Piso de jogo ativo aqui: 20 jogadores.'))
    rel.append('\n### Os 60 maiores jogos em português da amostra\n\n| Jogo | Online | Criado | Visitas | Subgênero | Criador |\n|---|---|---|---|---|---|')
    for j in sorted(pts, key=lambda j: -j.get('online', 0))[:60]:
        rel.append(f"| {j['nome'][:44]} | {j['online']:,} | {j['criado']} | {j.get('visitas',0):,} | {j.get('g2','')} | {j.get('criador','')[:22]} |".replace(',', '.'))
    # GARIMPO POR PALAVRA: palavras e pares de palavras nos nomes, sem lista previa
    PARAR = set('the a an of to in and for your my you is it on at or be with from by new upd update beta alpha game games roblox simulator tycoon rp roleplay obby story chapter ch v2 v3 ii iii de do da dos das um uma o os as e em no na para com x vs free vip pro max best fun testing test release event sale part early access remastered original official world'.split())
    def garimpo(base, piso, min_ccu, campo='nome'):
        grupos = {}
        for j in base:
            if j.get('online', 0) < piso:
                continue
            fonte = sem_acento(j.get('nome') or '') if campo == 'nome' else sem_acento((j.get('slug') or '').replace('-', ' '))
            ts = [t for t in re.findall(r'[a-z0-9+]{3,}', fonte) if t not in PARAR and not t.isdigit()]
            chaves = set(ts) | set(' '.join(ts[i:i + 2]) for i in range(len(ts) - 1))
            for k in chaves:
                grupos.setdefault(k, []).append(j)
        linhas = []
        for k, v in grupos.items():
            if 3 <= len(v) <= 40:
                m = metricas(v, hoje, piso)
                if m and m['ccu'] >= min_ccu and m['novos_500'] >= 1:
                    linhas.append((k, m))
        return sorted(linhas, key=lambda x: -x[1]['dpc'])[:70]
    gp = garimpo(jogos, 50, 3000)
    rel.append('\n## Garimpo por palavra (sem lista prévia)\n')
    rel.append(tabela(gp, 'Palavras nos nomes de jogos internacionais: poucos jogos, muita gente em cada um, e pelo menos um novo que pegou', 'De 3 a 40 jogos ativos com a palavra; ordenado por jogadores por concorrente sem o líder.'))
    gpb = garimpo(pts, 20, 150, campo='slug')
    rel.append(tabela(gpb, 'Mesma coisa só entre jogos em português'))
    # IMPORTACAO: temas fortes la fora com pouca ou nenhuma versao brasileira
    rel.append('\n## Temas fortes lá fora com pouca ou nenhuma versão brasileira\n\n| Tema | Online lá fora | Jogos ativos lá fora | Novos com 500+ lá fora | Jogos brasileiros ativos (20+) | Online nos brasileiros | Maior brasileiro |\n|---|---|---|---|---|---|---|')
    imp = []
    for rot, _t, rx in TEMAS_EN:
        r = re.compile(rx)
        m = metricas([j for j in jogos if not j['pt'] and r.search(j['txt'])], hoje, 50)
        if not m or m['ccu'] < 3000:
            continue
        mb = metricas([j for j in pts if r.search(j['txt'])], hoje, 20)
        imp.append((rot, m, mb))
    for rot, m, mb in sorted(imp, key=lambda x: ((x[2]['ativos'] if x[2] else 0), -x[1]['ccu'])):
        rel.append(f"| {rot} | {m['ccu']:,} | {m['ativos']} | {m['novos_500']} | {mb['ativos'] if mb else 0} | {mb['ccu'] if mb else 0:,} | {mb['ex'][0] if mb else '-'} |".replace(',', '.'))
    with open(os.path.join(AQUI, 'RELATORIO_RADAR.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(rel) + '\n')
    json.dump({'int_temas': li, 'int_generos': gi, 'br_temas': lb, 'br_generos': gb,
               'n': len(jogos), 'n_pt': len(pts), 'quando': snap['quando_utc']},
              open(os.path.join(DADOS, 'analise.json'), 'w'), ensure_ascii=False)
    log('relatorio escrito;', len(li), 'temas int;', len(gi), 'subgeneros;', len(lb), 'temas br;', len(pts), 'jogos pt')


if __name__ == '__main__':
    {'coletar': coletar, 'analisar': analisar}.get(sys.argv[1] if len(sys.argv) > 1 else '', lambda: print(__doc__))()
