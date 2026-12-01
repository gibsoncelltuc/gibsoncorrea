#!/usr/bin/env python3
"""Volume total por nicho: publico x gasto, e nao so gasto por pessoa.

Cruza o ranking oficial "Top Earning" (dados/top_earning_variantes.json, gerado por dinheiro.py)
com o snapshot do radar. Para cada subgenero e para cada formato de massa calcula:
volume total por mes, quanto vale cada 1.000 jogadores simultaneos, quanto sobra por jogo,
quanto os jogos novos (ate 120 dias) estao pegando e quanto do dinheiro esta em jogo antigo.

Estimativa em dolar: US$ 14 milhoes / posto (mundo). Brasil: 4% de US$ 134 mi por mes, mesma curva.
Uso: python3 volume.py   ->  RELATORIO_VOLUME.md e dados/volume.json
"""
import collections, glob, gzip, json, os, re
from datetime import datetime
import radar

A = 14e6
H478 = sum(1 / i for i in range(1, 479))
A_BR = 0.04 * 134e6 / H478
NOVO, VELHO, PISO, PISO_BR = 120, 730, 50, 20

PT = {'Deathmatch Shooter': 'Tiro', 'Tycoon': 'Magnata (inclui "roube um…")', 'Action RPG': 'RPG de ação (anime)',
      'Battlegrounds & Fighting': 'Luta', 'Incremental Simulator': 'Incremental', 'Tower Defense': 'Defesa de torre',
      'Escape': 'Terror de fuga', 'Sports': 'Esportes', 'Vehicle Sim': 'Veículos', 'Life': 'Roleplay de vida',
      'Pet Care': 'Cuidar de pets', '1 vs All': '1 contra todos', 'Animal Sim': 'Sobrevivência animal',
      'Dress Up': 'Moda', 'Open World Action': 'Mundo aberto de ação', 'Physics Sim': 'Física e boneco de pano',
      'Turn-based RPG': 'RPG por turnos', 'Sandbox': 'Sandbox', 'Tower Obby': 'Obby de torre', 'Story': 'História',
      'Minigame': 'Minijogos', 'Classic Obby': 'Obby clássico', 'Hide & Seek': 'Esconde-esconde', 'Survival': 'Sobrevivência',
      'Racing': 'Corrida', 'Idle': 'Idle', 'Quiz': 'Quiz', 'Music & Rhythm': 'Música e ritmo', 'Exploration': 'Exploração',
      'Morph Roleplay': 'Roleplay de transformação', 'PvE Shooter': 'Tiro contra monstros', 'Runner': 'Corrida de obstáculos',
      'Childhood Game': 'Brincadeiras de infância', 'Coloring & Drawing': 'Colorir e desenhar', 'Showcase & Hub': 'Vitrine',
      'Board & Card Games': 'Tabuleiro e cartas', 'Avatar Shopping': 'Compras de avatar', 'Music & Audio': 'Música',
      'Match & Merge': 'Juntar e combinar', 'Open World & Survival RPG': 'RPG de sobrevivência', 'Scavenger Hunt': 'Caça ao tesouro',
      'Video': 'Vídeo', 'Word': 'Palavras', 'Escape Room': 'Sala de fuga', 'Battle Royale': 'Battle royale'}

FORMATOS = [
    ('"Crie um…" (raise)', r'\braise'),
    ('"Roube um…" (steal)', r'\bsteal'),
    ('"Jogue X para…" (throw, for animals)', r'\bthrow|for animals|for monsters'),
    ('"+1 …" e incremental', r'\+1|incremental'),
    ('Clicker / tap', r'clicker|\btap\b'),
    ('Pescar', r'fish'),
    ('Minerar / cavar', r'\bmine\b|mining|\bdig'),
    ('Plantar / jardim', r'garden|\bgrow\b|\bplant|\bseed'),
    ('Limpar / satisfatório / ASMR', r'clean|\bwash|satisf|asmr|squish'),
    ('Juntar (merge)', r'\bmerge'),
    ('Forja / fabricar', r'forge|blacksmith|\bcraft'),
    ('Comer / mukbang', r'\beat\b|eating|mukbang'),
    ('Abrir cartas / pacotes', r'card opening|\bpack|\bcards?\b'),
    ('Sorte / RNG', r'\brng\b|\bluck|\baura'),
    ('Loja / negócio (magnata de comércio)', r'\bshop\b|\bstore\b|empire|business|restaurant|bakery|cafe|barber|motel|hotel'),
    ('Pets (simulador)', r'\bpets?\b'),
    ('Carros: batida, arrancada, tuning', r'crash|drag|tuning|\bcars?\b|driving'),
    ('Luta com física (soco, boneco de pano)', r'punch|ragdoll|boxing|mma'),
    ('Anime (qualquer formato)', r'anime|jujutsu|piece|slayer|shinobi|titan'),
    ('Sobreviver X noites ou dias', r'\d+ (nights|days)|stay the night|overnight'),
]


def us(v):
    if not v:
        return '—'
    return 'US$ ' + (f"{v/1e6:.2f} mi".replace('.', ',') if v >= 1e6 else f"{v/1e3:.0f} mil")


def gente(v):
    return f"{v/1e6:.2f} mi".replace('.', ',') if v >= 1e6 else f"{v/1e3:.0f} mil"


def pc(v, casas=0):
    return f"{v*100:.{casas}f}%".replace('.', ',')


def carregar():
    T = json.load(open(os.path.join(radar.DADOS, 'top_earning_variantes.json')))
    arq = sorted(glob.glob(os.path.join(radar.DADOS, 'snapshot_*.json.gz')))[-1]
    snap = json.load(gzip.open(arq, 'rt'))
    hoje = datetime.strptime(snap['quando_utc'][:8], '%Y%m%d')
    J = {}
    for j in snap['jogos']:
        if not j.get('criado'):
            continue
        j['d'] = (hoje - datetime.strptime(j['criado'], '%Y-%m-%d')).days
        j['txt'] = radar.sem_acento((j.get('nome') or '') + ' ' + (j.get('slug') or '').replace('-', ' '))
        J[j['id']] = j
    return T, J, hoje.strftime('%d/%m/%Y')


def bloco(lista, rk, a):
    """Metricas de volume de um conjunto de jogos. rk = posto no ranking de faturamento; a = dolar do 1o posto."""
    at = [j for j in lista if j.get('online', 0) >= PISO]
    on = sum(j['online'] for j in at)
    R = sorted((j for j in lista if j['id'] in rk), key=lambda j: rk[j['id']])
    d = lambda j: a / rk[j['id']]
    vol = sum(d(j) for j in R)
    nat = [j for j in at if j['d'] <= NOVO]
    nR = [j for j in R if j['d'] <= NOVO]
    nv = sorted(d(j) for j in nR)
    non = sorted(j['online'] for j in nat)
    return dict(ativos=len(at), online=on, rank=len(R), vol=vol,
                por_mil=vol / on * 1000 if on else 0,
                sem_lider=(vol - d(R[0])) / max(len(at) - 1, 1) if R else 0,
                lider=d(R[0]) / vol if R else 0, lider_nome=R[0]['nome'] if R else '',
                velho=sum(d(j) for j in R if j['d'] > VELHO) / vol if vol else 0,
                novos=len(nat), novos_rank=len(nR), novos_vol=sum(nv),
                novos_med_on=non[len(non) // 2] if non else 0,
                novos_mil=sum(1 for x in non if x >= 1000),
                novos_med_us=nv[len(nv) // 2] if nv else 0,
                taxa=len(nR) / len(nat) if nat else 0,
                ex=[f"{j['nome'][:28].strip()} ({rk[j['id']]}º)" for j in nR[:3]])


def main():
    T, J, quando = carregar()
    rk = {u: i + 1 for i, (u, _n, _c) in enumerate(T['all/all'])}
    rb = {u: i + 1 for i, (u, _n, _c) in enumerate(T['all/br'])}
    G = collections.defaultdict(list)
    for j in J.values():
        if j.get('g2'):
            G[j['g2']].append(j)
    M = {g: bloco(l, rk, A) for g, l in G.items()}
    B = {g: bloco(l, rb, A_BR) for g, l in G.items()}
    tot = sum(m['vol'] for m in M.values())
    totb = sum(m['vol'] for m in B.values())
    totn = sum(m['novos_vol'] for m in M.values())
    totrk = sum(A / p for u, p in rk.items() if u in J)
    nome = lambda g: PT.get(g, g)

    # jogos de origem brasileira por subgenero: ativos, online, no ranking do Brasil, dolar
    PTB = collections.defaultdict(lambda: [0, 0, 0, 0.0])
    for j in J.values():
        if j.get('online', 0) >= PISO_BR and radar.eh_pt(j):
            c = PTB[j.get('g2') or '']
            c[0] += 1
            c[1] += j['online']
            if j['id'] in rb:
                c[2] += 1
                c[3] += A_BR / rb[j['id']]

    L = [f'# Volume total por nicho (público × gasto)\n\nMedição de {quando}. Estimativa: US$ 14 milhões ÷ posição no ranking oficial de faturamento (mundo); '
         f'Brasil: 4% do gasto mundial, mesma curva ({us(A_BR)} ÷ posição). Ordem de grandeza.\n',
         f'Total mapeado: mundo {us(tot)}/mês; Brasil {us(totb)}/mês. Jogo novo = criado há {NOVO} dias ou menos. Jogo ativo = {PISO}+ jogadores.\n',
         '## 1. Mundo: volume por subgênero\n',
         '| Subgênero | Volume por mês | Fatia | Jogadores simultâneos | US$ por 1.000 simultâneos | Jogos ativos | US$ por jogo, sem o líder | Líder leva | Em jogos com 2+ anos |',
         '|---|---|---|---|---|---|---|---|---|']
    for g in sorted(M, key=lambda g: -M[g]['vol']):
        m = M[g]
        if m['vol'] < 1e5:
            continue
        L.append(f"| {nome(g)} | {us(m['vol'])} | {pc(m['vol']/tot, 1)} | {gente(m['online'])} | {us(m['por_mil'])} | {m['ativos']} | {us(m['sem_lider'])} | {pc(m['lider'])} | {pc(m['velho'])} |")

    L += ['', '## 2. Mundo: quanto os jogos novos estão pegando\n',
          f'Soma do dinheiro de jogos novos no ranking: {us(totn)}/mês.\n',
          '| Subgênero | Novos ativos | Mediana de jogadores | Novos com 1.000+ | Novos no ranking | Taxa | Dinheiro dos novos | Fatia do dinheiro novo | Mediana de quem entrou | Exemplos |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for g in sorted(M, key=lambda g: (-M[g]['novos_vol'], -M[g]['novos'])):
        m = M[g]
        if m['novos'] < 5 and not m['novos_rank']:
            continue
        L.append(f"| {nome(g)} | {m['novos']} | {m['novos_med_on']} | {m['novos_mil']} | {m['novos_rank']} | {pc(m['taxa'])} | {us(m['novos_vol'])} | {pc(m['novos_vol']/totn)} | {us(m['novos_med_us'])} | {'; '.join(m['ex'])} |")

    L += ['', '## 3. Brasil: volume por subgênero\n',
          f'Jogo brasileiro = nome ou descrição em português; ativo = {PISO_BR}+ jogadores.\n',
          '| Subgênero | Volume por mês | Fatia | Jogos no ranking | Novos no ranking | Dinheiro dos novos | Líder | Jogos brasileiros ativos | Brasileiros no ranking | Dinheiro dos brasileiros |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for g in sorted(B, key=lambda g: -B[g]['vol']):
        m = B[g]
        if m['vol'] < 3e4:
            continue
        bp = PTB.get(g, [0, 0, 0, 0.0])
        L.append(f"| {nome(g)} | {us(m['vol'])} | {pc(m['vol']/totb, 1)} | {m['rank']} | {m['novos_rank']} | {us(m['novos_vol'])} | {m['lider_nome'][:30].strip()} ({pc(m['lider'])}) | {bp[0]} | {bp[2]} | {us(bp[3])} |")
    tb = [sum(c[i] for c in PTB.values()) for i in range(4)]
    L.append(f"\nJogos brasileiros somados: {tb[0]} ativos, {gente(tb[1])} jogadores, {tb[2]} no ranking do Brasil, {us(tb[3])}/mês ({pc(tb[3]/(A_BR*H478), 1)} do gasto estimado do país).")

    L += ['', '## 4. Formatos de massa (pelo nome do jogo)\n',
          '| Formato | Jogos ativos | Jogadores | Volume por mês | US$ por 1.000 simultâneos | Novos ativos | Novos no ranking | Taxa | Mediana de quem entrou | No ranking do Brasil |',
          '|---|---|---|---|---|---|---|---|---|---|']
    F = []
    for rot, rx in FORMATOS:
        r = re.compile(rx)
        l = [j for j in J.values() if r.search(j['txt'])]
        m = bloco(l, rk, A)
        m['br'] = sum(1 for j in l if j['id'] in rb)
        F.append((rot, m))
    for rot, m in sorted(F, key=lambda x: (-x[1]['taxa'], -x[1]['vol'])):
        L.append(f"| {rot} | {m['ativos']} | {gente(m['online'])} | {us(m['vol'])} | {us(m['por_mil'])} | {m['novos']} | {m['novos_rank']} | {pc(m['taxa'])} | {us(m['novos_med_us'])} | {m['br']} |")

    L += ['', '## 5. Jogos do ranking mundial por mês de criação (2026)\n', '| Mês | Jogos | Dinheiro por mês |', '|---|---|---|']
    mes = collections.defaultdict(lambda: [0, 0.0])
    n26 = v26 = n = 0
    for u, p in rk.items():
        j = J.get(u)
        if not j:
            continue
        n += 1
        if j['criado'].startswith('2026'):
            mes[j['criado'][:7]][0] += 1
            mes[j['criado'][:7]][1] += A / p
            n26 += 1
            v26 += A / p
    for k in sorted(mes):
        L.append(f"| {k[5:]}/{k[:4]} | {mes[k][0]} | {us(mes[k][1])} |")
    L.append(f"\nCriados em 2026: {n26} de {n} jogos mapeados, com {pc(v26/totrk)} do dinheiro.")

    open(os.path.join(radar.AQUI, 'RELATORIO_VOLUME.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump({'mundo': M, 'brasil': B, 'formatos': dict(F), 'brasileiros': dict(PTB),
               'total_mundo': tot, 'total_brasil': totb, 'total_novos': totn},
              open(os.path.join(radar.DADOS, 'volume.json'), 'w'), ensure_ascii=False, indent=1)
    print('ok', us(tot), us(totb), us(totn))


if __name__ == '__main__':
    main()
