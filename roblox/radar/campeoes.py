#!/usr/bin/env python3
"""Campeoes de cada mundo: quem paga mais e onde esta a lacuna, no mercado internacional e no Brasil.

Usa o snapshot do radar e o ranking oficial de faturamento (mundo e Brasil).
- Paga mais: dolar por 1.000 jogadores e dolar por jogo sem o lider.
- Lacuna: de cada 100 jogos novos (ate 120 dias, 50+ jogadores), quantos ja entraram no ranking de faturamento, e quanto levam.
Uso: python3 campeoes.py  ->  RELATORIO_CAMPEOES.md
"""
import collections, os, re
import radar, volume, nichos, bolso

A, A_BR = volume.A, volume.A_BR


def bolso_txt(bruto, eua=bolso.EUA_GLOBAL, empresa=False):
    if not bruto:
        return '—'
    b = bolso.pessoa_fisica(bruto, eua)
    t = f"{bolso.us(b['bolso_usd'])} = {bolso.brl(b['bolso_brl'])}"
    if empresa:
        e = bolso.empresa_simples(bruto, eua)
        if e and e['bolso_brl'] > b['bolso_brl']:
            t = f"{bolso.us(e['bolso_usd'])} = {bolso.brl(e['bolso_brl'])} (empresa)"
    return t


def main():
    T, J, quando = volume.carregar()
    rk = {u: i + 1 for i, (u, _n, _c) in enumerate(T['all/all'])}
    rb = {u: i + 1 for i, (u, _n, _c) in enumerate(T['all/br'])}
    G = collections.defaultdict(list)
    for j in J.values():
        if j.get('g2'):
            G[j['g2']].append(j)

    # conjuntos: subgeneros + nichos refinados + formatos
    C = collections.OrderedDict()
    for g, l in G.items():
        C[volume.PT.get(g, g)] = ('subgênero', l)
    C['Sobrevivência animal'] = ('nicho', nichos.membros(J, nichos.NICHOS['animal']))
    C['Defesa de torre'] = ('nicho', nichos.membros(J, nichos.NICHOS['td']))
    fis = nichos.membros(J, nichos.NICHOS['fisica'])
    usados = set()
    for rot, rx in nichos.NICHOS['fisica']['sub']:
        r = re.compile(rx)
        S = [j for j in fis if j['id'] not in usados and r.search(j['txt'])]
        usados |= {j['id'] for j in S}
        C[rot] = ('tipo', S)
    for rot, rx in volume.FORMATOS:
        r = re.compile(rx)
        C[rot.replace(' (raise)', '').replace(' (steal)', '').replace(' (throw, for animals)', '')] = ('formato', [j for j in J.values() if r.search(j['txt'])])
    C.pop('Física e boneco de pano', None)

    M = {k: volume.bloco(l, rk, A) for k, (_t, l) in C.items()}
    B = {k: volume.bloco(l, rb, A_BR) for k, (_t, l) in C.items()}
    tipo = {k: t for k, (t, _l) in C.items()}

    # jogos brasileiros por conjunto
    BRJ = {}
    for k, (_t, l) in C.items():
        pt = [j for j in l if j.get('online', 0) >= volume.PISO_BR and radar.eh_pt(j)]
        BRJ[k] = (len(pt), sum(A_BR / rb[j['id']] for j in pt if j['id'] in rb))
    totb = sum(B[volume.PT.get(g, g)]['vol'] for g in G if volume.PT.get(g, g) in B)

    L = ['# Campeões de cada mundo: quem paga mais e onde está a lacuna\n',
         f'Medição de {quando}. Bruto = US$ 14 milhões ÷ posição no ranking oficial de faturamento (mundo) ou US$ 794 mil ÷ posição (Brasil, supondo 4% do gasto mundial); pode errar em 50%. '
         f'No bolso = pessoa física, com dólar a R$ {bolso.CAMBIO:.2f}'.replace('5.57', '5,57') + '; no Brasil mostro a empresa no Simples quando ela rende mais.\n',
         'Jogo novo = criado há 120 dias ou menos, com 50+ jogadores. Subgênero é a classificação oficial; nicho, tipo e formato são separados pelo nome do jogo.\n']

    # ---- MUNDO: paga mais
    L += ['## 1. Mundo: quem paga mais por jogador\n',
          '| # | Nicho | Cada 1.000 jogadores valem (bruto/mês) | No bolso | Jogos ativos | Líder leva | Observação |', '|---|---|---|---|---|---|---|']
    cand = [k for k in M if tipo[k] in ('subgênero', 'nicho', 'tipo') and M[k]['vol'] >= 5e5 and k not in ('Sobrevivência animal (subgênero)',)]
    cand = [k for k in cand if not (tipo[k] == 'subgênero' and k in ('Sobrevivência animal', 'Defesa de torre'))]
    obs = lambda m: 'quase tudo é do líder' if m['lider'] >= .7 else ('fechado: dinheiro em jogo antigo' if m['velho'] >= .6 and m['taxa'] < .12 else ('porta aberta' if m['taxa'] >= .15 and m['novos_rank'] >= 2 else ''))
    for i, k in enumerate(sorted(cand, key=lambda k: -M[k]['por_mil'])[:8], 1):
        m = M[k]
        L.append(f"| {i} | {k} | {volume.us(m['por_mil'])} | {bolso_txt(m['por_mil'])} | {m['ativos']} | {volume.pc(m['lider'])} | {obs(m)} |")
    L += ['', '## 2. Mundo: quem paga mais por jogo (sem contar o líder)\n',
          '| # | Nicho | Por jogo ativo, sem o líder (bruto/mês) | No bolso | Jogos ativos | Dinheiro em jogos com 2+ anos | Novos que entraram |', '|---|---|---|---|---|---|---|']
    for i, k in enumerate(sorted(cand, key=lambda k: -M[k]['sem_lider'])[:8], 1):
        m = M[k]
        L.append(f"| {i} | {k} | {volume.us(m['sem_lider'])} | {bolso_txt(m['sem_lider'])} | {m['ativos']} | {volume.pc(m['velho'])} | {m['novos_rank']} de {m['novos']} |")

    # ---- MUNDO: lacuna
    L += ['', '## 3. Mundo: onde está a lacuna (porta de entrada para jogo novo)\n',
          '| # | Nicho ou formato | Jogos ativos | Novos ativos | Novos que entraram | Taxa | Mediana bruta de quem entrou | No bolso | Cada 1.000 jogadores valem |', '|---|---|---|---|---|---|---|---|---|']
    lac = [k for k in M if M[k]['novos_rank'] >= 2 and M[k]['novos'] >= 8 and tipo[k] != 'subgênero' or (tipo[k] == 'subgênero' and M[k]['novos_rank'] >= 4)]
    lac = [k for k in lac if k in M]
    for i, k in enumerate(sorted(set(lac), key=lambda k: -M[k]['taxa'])[:14], 1):
        m = M[k]
        L.append(f"| {i} | {k} | {m['ativos']} | {m['novos']} | {m['novos_rank']} | {volume.pc(m['taxa'])} | {volume.us(m['novos_med_us'])} | {bolso_txt(m['novos_med_us'])} | {volume.us(m['por_mil'])} |")

    # ---- BRASIL: paga mais
    L += ['', '## 4. Brasil: onde está o dinheiro\n',
          '| # | Subgênero | Volume por mês no Brasil | Fatia do gasto do país | Jogos no ranking do Brasil | Por jogo do ranking, sem o líder | No bolso | Líder |', '|---|---|---|---|---|---|---|---|']
    subs = [volume.PT.get(g, g) for g in G]
    for i, k in enumerate(sorted([k for k in subs if k in B and B[k]['vol'] >= 3e4], key=lambda k: -B[k]['vol'])[:10], 1):
        b = B[k]
        sl = (b['vol'] * (1 - b['lider'])) / max(b['rank'] - 1, 1)
        L.append(f"| {i} | {k} | {volume.us(b['vol'])} | {volume.pc(b['vol']/totb, 1)} | {b['rank']} | {volume.us(sl)} | {bolso_txt(sl, bolso.EUA_BRASIL, True)} | {b['lider_nome'][:26].strip()} ({volume.pc(b['lider'])}) |")

    # ---- BRASIL: lacuna
    L += ['', '## 5. Brasil: onde está a lacuna (dinheiro que jogo novo pega e quase nenhum brasileiro disputa)\n',
          '| # | Nicho ou formato | Dinheiro dos jogos novos no Brasil (mês) | Novos no ranking do Brasil | Mediana bruta de um novo | No bolso | Jogos brasileiros ativos | Dinheiro dos brasileiros |', '|---|---|---|---|---|---|---|---|']
    lb = [k for k in B if B[k]['novos_rank'] >= 2]
    for i, k in enumerate(sorted(lb, key=lambda k: -B[k]['novos_vol'])[:14], 1):
        b = B[k]
        n, d = BRJ[k]
        L.append(f"| {i} | {k} | {volume.us(b['novos_vol'])} | {b['novos_rank']} | {volume.us(b['novos_med_us'])} | {bolso_txt(b['novos_med_us'], bolso.EUA_BRASIL, True)} | {n} | {volume.us(d) if d else 'zero'} |")

    open(os.path.join(radar.AQUI, 'RELATORIO_CAMPEOES.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
