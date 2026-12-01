#!/usr/bin/env python3
"""Estudo de perto de nichos: sobrevivencia animal, defesa de torre e fisica/boneco de pano (magnata como referencia).

Cruza, para cada nicho: dinheiro (ranking oficial), jogadores, idade dos jogos, jogos novos, aparelho e pais em que fatura,
criadores, aprovacao, e o que cada jogo vende (passes e produtos, com preco, pela API publica), mais a idade indicada.
Nicho = subgenero oficial OU nome do jogo batendo com o tema.

Uso: python3 nichos.py coletar   (baixa passes, produtos e idade indicada; uns 5 minutos)
     python3 nichos.py           (so analisa; escreve RELATORIO_3_NICHOS.md)
"""
import collections, json, os, re, statistics, sys, time, urllib.request
import radar, volume, bolso

A = volume.A
NICHOS = collections.OrderedDict([
    ('animal', dict(nome='Sobrevivência animal', g2='Animal Sim', rx=r'animal surviv|\bwol(f|ves)|feral|wildlife|savannah|creature|sonaria',
                    sub=[('Dinossauros e criaturas', r'dino|creature|sonaria|kaiju|dragon|ravos|extinction'),
                         ('Lobos, felinos e savana', r'wol(f|ves)|feral|\bcats?\b|lion|savannah|wildlife|animal sim'),
                         ('Colônia e insetos', r'\bants?\b|colony|\bbees?\b|insect'),
                         ('Aves, cavalos e outros', r'feather|bird|horse')])),
    ('td', dict(nome='Defesa de torre', g2='Tower Defense', rx=r'tower defen[cs]e|\btd\b',
                sub=[('Anime', r'anime|vanguard|sorcerer|all star|crossover|undertale|jujutsu|slayer|shinobi|piece'),
                     ('Meme (toilet, cameraman, brainrot)', r'toilet|skibi|cameraman|brainrot'),
                     ('Clássico e militar', r'tower defense simulator|defense x|retro|military|\btds\b|\btdx\b')])),
    ('fisica', dict(nome='Física e boneco de pano', g2='Physics Sim', rx=r'ragdoll|physics|crash|soft.?body|dummy',
                    sub=[('Boneco de pano com luta, poderes ou progressão', r'mma|wars|fight|battle|powers|mechs|kaiju|defeat|counter|boxing'),
                         ('Batida de carro e avião', r'crash'),
                         ('Boneco de pano livre (playground, experimento)', r'ragdoll|dummy')])),
    ('magnata', dict(nome='Magnata (referência)', g2='Tycoon', rx=None, sub=[])),
])
SORTEIO = re.compile(r'summon|spin|roll|crate|\begg|luck|gacha|chest|\bpack|loot|mystery|trait|shiny|reroll|random', re.I)
MOEDA = re.compile(r'gems?|coins?|cash|money|gold|diamonds?|tokens?|bucks|points|\d+[km]?\s*(gems|coins)', re.I)
ARQ = os.path.join(radar.DADOS, 'detalhe_nichos.json')
TETO = 100000   # preco acima disso e item de vitrine, nao venda real
VAR = [('all/all', 'Mundo'), ('high_end_phone/all', 'Celular'), ('computer/all', 'Computador'), ('console/all', 'Console'), ('all/us', 'EUA'), ('all/br', 'Brasil')]


def membros(J, n):
    r = re.compile(n['rx']) if n['rx'] else None
    return [j for j in J.values() if j.get('g2') == n['g2'] or (r and r.search(j['txt']))]


def get(url, corpo=None):
    for t in range(4):
        try:
            req = urllib.request.Request(url, data=json.dumps(corpo).encode() if corpo else None,
                                         headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json', 'Content-Type': 'application/json'})
            return json.load(urllib.request.urlopen(req, timeout=30))
        except Exception as e:
            if getattr(e, 'code', 0) in (400, 403, 404):
                return None
            time.sleep(2 + 3 * t)
    return None


def coletar():
    T, J, _ = volume.carregar()
    rk = {u: i + 1 for i, (u, _n, _c) in enumerate(T['all/all'])}
    em_algum = set(u for k, _ in VAR for u, _n, _c in T[k])
    D = json.load(open(ARQ)) if os.path.exists(ARQ) else {}
    alvo = []
    for k, n in NICHOS.items():
        M = membros(J, n)
        rank = sorted([j for j in M if j['id'] in em_algum], key=lambda j: rk.get(j['id'], 999))
        if k == 'magnata':
            rank = rank[:22]
            resto = []
        else:
            resto = sorted([j for j in M if j['id'] not in em_algum and j.get('online', 0) >= 300], key=lambda j: -j['online'])[:max(0, 30 - len(rank))]
        alvo += [(k, j) for j in rank + resto]
    radar.log(f'jogos a detalhar: {len(alvo)}')
    for i, (k, j) in enumerate(alvo):
        u = str(j['id'])
        if u in D:
            continue
        passes = (get(f'https://apis.roblox.com/game-passes/v1/universes/{u}/game-passes?passView=Full&pageSize=100') or {}).get('gamePasses') or []
        prod, cur = [], ''
        for _ in range(3):
            d = get(f'https://apis.roblox.com/developer-products/v2/universes/{u}/developerproducts?limit=100' + (f'&cursor={cur}' if cur else '')) or {}
            prod += d.get('developerProducts') or []
            cur = d.get('nextPageCursor') or ''
            if not cur:
                break
        idade = get('https://apis.roblox.com/experience-guidelines-api/experience-guidelines/get-age-recommendation', {'universeId': u}) or {}
        s = ((idade.get('ageRecommendationDetails') or {}).get('summary') or {}).get('ageRecommendation') or {}
        D[u] = dict(passes=[(p.get('name') or '', p.get('price')) for p in passes if p.get('isForSale') and p.get('price')],
                    produtos=[(p.get('Name') or '', p.get('PriceInRobux')) for p in prod if p.get('IsForSale') and p.get('PriceInRobux')],
                    mais_produtos=bool(cur), maturidade=s.get('contentMaturity') or '', idade_min=s.get('minimumAge'),
                    descritores=[x.get('name') for x in (idade.get('ageRecommendationDetails') or {}).get('descriptorUsages') or [] if x.get('contains')])
        if i % 10 == 0:
            radar.log(f'{i}/{len(alvo)} {j["nome"][:30]} passes {len(D[u]["passes"])} produtos {len(D[u]["produtos"])} {D[u]["maturidade"]}')
            json.dump(D, open(ARQ, 'w'), ensure_ascii=False)
        time.sleep(0.25)
    json.dump(D, open(ARQ, 'w'), ensure_ascii=False)
    radar.log('salvo', ARQ, len(D))


def med(v):
    v = [x for x in v if x is not None]
    return statistics.median(v) if v else 0


def us(v):
    return volume.us(v)


def pc(v, c=0):
    return volume.pc(v, c)


def mil(n):
    return f"{n:,}".replace(',', '.')


def analisar():
    T, J, quando = volume.carregar()
    D = json.load(open(ARQ)) if os.path.exists(ARQ) else {}
    R = {k: {u: i + 1 for i, (u, _n, _c) in enumerate(T[k])} for k, _ in VAR}
    rk = R['all/all']
    H = {k: sum(1 / p for p in R[k].values()) for k, _ in VAR}
    todos_rank = [J[u] for u in rk if u in J]
    cria_n = collections.Counter(j['criador'] for j in todos_rank)
    aprov = lambda j: j['up'] / (j['up'] + j['down']) if j.get('up') and (j['up'] + j['down']) else None
    favm = lambda j: j['fav'] / j['visitas'] * 1000 if j.get('visitas') else None

    def loja(j):
        d = D.get(str(j['id']))
        if not d:
            return None
        pp = [p for _n, p in d['passes'] if p <= TETO]
        pr = [p for _n, p in d['produtos'] if p <= TETO]
        nomes = [n for n, _p in d['passes'] + d['produtos']]
        return dict(n_pass=len(pp), n_prod=len(pr), med_pass=med(pp), max_pass=max(pp or [0]), med_prod=med(pr), max_item=max(pp + pr or [0]),
                    caro=sum(1 for p in pp + pr if p >= 5000), sorteio=sum(1 for n in nomes if SORTEIO.search(n)),
                    moeda=sum(1 for n in nomes if MOEDA.search(n)), mat=d['maturidade'], idade=d['idade_min'], mais=d['mais_produtos'])

    L = [f'# Três nichos de perto: sobrevivência animal, defesa de torre e física com boneco de pano\n',
         f'Medição de {quando}. Dinheiro: US$ 14 milhões ÷ posição no ranking oficial de faturamento, bruto por mês (pode errar em 50%). '
         f'"No bolso" é pessoa física, jogo mundial (bolso.py), com dólar a R$ {bolso.CAMBIO:.2f}.'.replace('5.57', '5,57') + '\n',
         'Nicho = subgênero oficial ou nome do jogo batendo com o tema. Magnata entra só como referência.\n']
    res = {}
    for k, n in NICHOS.items():
        M = membros(J, n)
        m = volume.bloco(M, rk, A)
        rank = sorted([j for j in M if j['id'] in rk], key=lambda j: rk[j['id']])
        novos = [j for j in rank if j['d'] <= volume.NOVO]
        m['novo_pct'] = m['novos_vol'] / m['vol'] if m['vol'] else 0
        m['top3'] = sum(A / rk[j['id']] for j in rank[:3]) / m['vol'] if m['vol'] else 0
        m['idx'] = {}
        base = sum(1 / rk[j['id']] for j in rank) / H['all/all']
        for kk, _r in VAR:
            f = sum(1 / R[kk][j['id']] for j in M if j['id'] in R[kk]) / H[kk]
            m['idx'][kk] = (f, f / base if base else 0, sum(1 for j in M if j['id'] in R[kk]))
        m['por_ccu'] = med([A / rk[j['id']] / max(j['online'], 1) * 1000 for j in rank])
        m['aprov'] = med([aprov(j) for j in rank])
        m['aprov_todos'] = med([aprov(j) for j in M if j.get('online', 0) >= 300])
        m['favm'] = med([favm(j) for j in rank])
        m['maxj'] = med([j.get('maxj') for j in rank])
        m['grupo'] = sum(1 for j in rank if j.get('tipo') == 'Group') / len(rank) if rank else 0
        m['estudio'] = sum(1 for j in rank if cria_n[j['criador']] >= 2) / len(rank) if rank else 0
        m['idade_med'] = med([j['d'] for j in rank])
        m['velho5'] = sum(1 for j in rank if j['d'] > 1825)
        lj = [x for x in (loja(j) for j in rank) if x]
        m['loja'] = dict(n=len(lj), n_pass=med([x['n_pass'] for x in lj]), n_prod=med([x['n_prod'] for x in lj]), med_pass=med([x['med_pass'] for x in lj if x['n_pass']]),
                         med_prod=med([x['med_prod'] for x in lj if x['n_prod']]), max_item=med([x['max_item'] for x in lj]),
                         caro=sum(1 for x in lj if x['caro']) / len(lj) if lj else 0, sorteio=sum(1 for x in lj if x['sorteio'] >= 2) / len(lj) if lj else 0,
                         moeda=sum(1 for x in lj if x['moeda'] >= 3) / len(lj) if lj else 0,
                         mat=collections.Counter(x['mat'] or '?' for x in lj))
        res[k] = (n, M, m, rank, novos)

    ks = list(NICHOS)
    def tab(titulo, linhas):
        out = ['', f'## {titulo}\n', '| | ' + ' | '.join(NICHOS[k]['nome'] for k in ks) + ' |', '|---|' + '---|' * len(ks)]
        for rot, f in linhas:
            out.append(f'| {rot} | ' + ' | '.join(f(res[k][2], res[k]) for k in ks) + ' |')
        return out

    L += tab('1. Tamanho e dinheiro', [
        ('Jogos ativos (50+ jogadores)', lambda m, r: str(m['ativos'])),
        ('Jogadores simultâneos', lambda m, r: volume.gente(m['online'])),
        ('Jogos no ranking de faturamento', lambda m, r: str(m['rank'])),
        ('Volume por mês (bruto)', lambda m, r: us(m['vol'])),
        ('Cada 1.000 jogadores valem (nicho inteiro)', lambda m, r: us(m['por_mil'])),
        ('Cada 1.000 jogadores valem (mediana dos jogos do ranking)', lambda m, r: us(m['por_ccu'])),
        ('Por jogo ativo, sem o líder', lambda m, r: us(m['sem_lider'])),
        ('Líder leva', lambda m, r: pc(m['lider'])),
        ('Os 3 maiores levam', lambda m, r: pc(m['top3'])),
    ])
    L += tab('2. Porta de entrada e duração', [
        ('Jogos novos ativos (até 120 dias)', lambda m, r: str(m['novos'])),
        ('Novos que entraram no ranking', lambda m, r: f"{m['novos_rank']} ({pc(m['taxa'])})"),
        ('Dinheiro dos novos por mês', lambda m, r: us(m['novos_vol'])),
        ('Parte do dinheiro do nicho que está em jogo novo', lambda m, r: pc(m['novo_pct'])),
        ('Mediana bruta de quem entrou', lambda m, r: us(m['novos_med_us'])),
        ('Mediana no bolso de quem entrou', lambda m, r: (lambda b: f"{us(b['bolso_usd'])} = {bolso.brl(b['bolso_brl'])}")(bolso.pessoa_fisica(m['novos_med_us'])) if m['novos_med_us'] else '—'),
        ('Parte do dinheiro em jogos com 2+ anos', lambda m, r: pc(m['velho'])),
        ('Idade mediana dos jogos do ranking', lambda m, r: f"{m['idade_med']:.0f} dias"),
        ('Jogos do ranking com mais de 5 anos', lambda m, r: str(m['velho5'])),
    ])
    L += tab('3. Onde fatura: aparelho e país (índice; acima de 1 = fatura mais ali que na média do mundo)', [
        (rot, (lambda kk: lambda m, r: f"{m['idx'][kk][1]:.1f}".replace('.', ',') + f" ({m['idx'][kk][2]} jogos)")(kk)) for kk, rot in VAR[1:]
    ])
    L += tab('4. Quem faz e como o público avalia', [
        ('Feitos por grupo (estúdio), não por conta pessoal', lambda m, r: pc(m['grupo'])),
        ('Criador com 2+ jogos no ranking mundial', lambda m, r: pc(m['estudio'])),
        ('Aprovação mediana (jogos do ranking)', lambda m, r: pc(m['aprov'])),
        ('Aprovação mediana (todos com 300+ jogadores)', lambda m, r: pc(m['aprov_todos'])),
        ('Favoritos por 1.000 visitas', lambda m, r: f"{m['favm']:.1f}".replace('.', ',')),
        ('Jogadores por servidor (mediana)', lambda m, r: f"{m['maxj']:.0f}"),
    ])
    L += tab('5. O que vendem (jogos do ranking; preço em Robux)', [
        ('Jogos com loja lida', lambda m, r: str(m['loja']['n'])),
        ('Passes à venda (mediana)', lambda m, r: f"{m['loja']['n_pass']:.0f}"),
        ('Produtos à venda (mediana; conta até 300)', lambda m, r: f"{m['loja']['n_prod']:.0f}"),
        ('Preço mediano do passe', lambda m, r: f"{m['loja']['med_pass']:.0f}"),
        ('Preço mediano do produto', lambda m, r: f"{m['loja']['med_prod']:.0f}"),
        ('Item mais caro (mediana entre os jogos)', lambda m, r: f"{m['loja']['max_item']:.0f}"),
        ('Jogos com item de 5.000+ Robux', lambda m, r: pc(m['loja']['caro'])),
        ('Jogos com venda de sorte ou sorteio (2+ itens)', lambda m, r: pc(m['loja']['sorteio'])),
        ('Jogos que vendem moeda do jogo (3+ itens)', lambda m, r: pc(m['loja']['moeda'])),
        ('Idade indicada', lambda m, r: ', '.join(f"{a} {b}" for a, b in m['loja']['mat'].most_common())),
    ])

    for k in ks[:3]:
        n, M, m, rank, novos = res[k]
        L += ['', f"## {n['nome']}: jogos no ranking\n",
              '| Mundo | EUA | Brasil | Celular | PC | Console | Jogo | Jogadores | Idade | Bruto por mês | No bolso | US$ por 1.000 jogadores | Aprovação | Itens à venda | Item mais caro | Criador |',
              '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        for j in rank:
            g = A / rk[j['id']]
            b = bolso.pessoa_fisica(g)
            x = loja(j) or {}
            p = lambda kk: str(R[kk].get(j['id'], '—'))
            ap = aprov(j)
            L.append(f"| {rk[j['id']]} | {p('all/us')} | {p('all/br')} | {p('high_end_phone/all')} | {p('computer/all')} | {p('console/all')} | {j['nome'][:34].strip().replace('|', '/')} | {mil(j['online'])} | {j['d']} d | {us(g)} | {us(b['bolso_usd'])} = {bolso.brl(b['bolso_brl'])} | {us(g / max(j['online'], 1) * 1000)} | {pc(ap) if ap else '—'} | "
                     f"{x.get('n_pass', '—')} passes, {x.get('n_prod', '—')}{'+' if x.get('mais') else ''} produtos | {x.get('max_item', '—')} | {j['criador'][:22]} |")
        L += ['', f"### {n['nome']}: por tipo de jogo\n", '| Tipo | Jogos ativos | Jogadores | No ranking | Volume por mês | US$ por 1.000 jogadores | Novos ativos | Novos no ranking |', '|---|---|---|---|---|---|---|---|']
        usados = set()
        for rot, rx in n['sub'] + [('Outros', '.')]:
            r = re.compile(rx)
            S = [j for j in M if j['id'] not in usados and r.search(j['txt'])]
            usados |= {j['id'] for j in S}
            b = volume.bloco(S, rk, A)
            L.append(f"| {rot} | {b['ativos']} | {volume.gente(b['online'])} | {b['rank']} | {us(b['vol'])} | {us(b['por_mil'])} | {b['novos']} | {b['novos_rank']} |")
        # maiores fora do ranking: publico sem dinheiro
        fora = sorted([j for j in M if j['id'] not in rk and j.get('online', 0) >= 1000], key=lambda j: -j['online'])[:6]
        if fora:
            L += ['', 'Maiores fora do ranking (têm público e faturam menos de US$ 29 mil por mês): '
                  + '; '.join(f"{j['nome'][:28].strip()} ({mil(j['online'])} jogadores, {j['d']} dias)" for j in fora) + '.']

    L += ['', '## Cruzamento: formato "crie um…" (raise, grow a, build a) com os temas dos três nichos\n',
          '| Jogo | Posição mundial | Jogadores | Idade | Subgênero |', '|---|---|---|---|---|']
    fr = re.compile(r'\braise|\bgrow an?\b|\bbuild an?\b|\bhatch')
    tm = re.compile(r'animal|wol(f|ves)|dino|dragon|\bants?\b|colony|creature|\bcats?\b|\bdogs?\b|horse|bird|\bzoo\b|tower defen|\btd\b|ragdoll')
    for j in sorted([j for j in J.values() if fr.search(j['txt']) and tm.search(j['txt']) and (j.get('online', 0) >= 300 or j['id'] in rk)], key=lambda j: (rk.get(j['id'], 999), -j['online']))[:22]:
        L.append(f"| {j['nome'][:44].strip().replace('|', '/')} | {rk.get(j['id'], '—')} | {mil(j['online'])} | {j['d']} d | {volume.PT.get(j.get('g2'), j.get('g2') or '—')} |")
    open(os.path.join(radar.AQUI, 'RELATORIO_3_NICHOS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'coletar':
        coletar()
    analisar()
