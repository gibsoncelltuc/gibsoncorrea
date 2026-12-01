#!/usr/bin/env python3
"""Dinheiro por nicho: cruza o ranking oficial "Top Earning" (por pais e aparelho) com o snapshot do radar.

Estimativa em dolar: pagamento mensal ~ A / posto, com A = US$ 14 milhoes (calibrado nos numeros oficiais:
os 10 maiores criadores receberam em media US$ 65,7 mi/ano e os 1.000 maiores ficam com ~85% de US$ 1,7 bi/ano).
E ordem de grandeza, nao extrato.  Uso: python3 dinheiro.py
"""
import collections, glob, gzip, json, os, urllib.parse
import radar

A = 14e6
VAR = [('all', 'all'), ('high_end_phone', 'all'), ('computer', 'all'), ('console', 'all'), ('all', 'br'), ('all', 'us')]


def lista(dev, cty):
    out, tok = [], ''
    for _ in range(8):
        d = radar.http(f'https://apis.roblox.com/explore-api/v1/get-sort-content?sessionId={radar.SESS}&sortId=top-earning&device={dev}&country={cty}'
                       + (f'&pageToken={urllib.parse.quote(tok)}' if tok else ''))
        g = (d or {}).get('games') or []
        out += g
        tok = (d or {}).get('nextPageToken') or ''
        if not tok or not g:
            break
    return [(x['universeId'], x['name'], x.get('playerCount', 0)) for x in out]


def main():
    T = {f'{a}/{b}': lista(a, b) for a, b in VAR}
    json.dump(T, open(os.path.join(radar.DADOS, 'top_earning_variantes.json'), 'w'), ensure_ascii=False)
    snap = json.load(gzip.open(sorted(glob.glob(os.path.join(radar.DADOS, 'snapshot_*.json.gz')))[-1], 'rt'))
    J = {j['id']: j for j in snap['jogos'] if j.get('criado')}
    ccu = collections.Counter()
    for j in J.values():
        if j.get('g2'):
            ccu[j['g1'] + ' / ' + j['g2']] += j.get('online', 0)
    tot = sum(ccu.values())

    def fatia(key):
        w = collections.Counter()
        for i, (u, _n, _c) in enumerate(T[key]):
            j = J.get(u)
            if j and j.get('g2'):
                w[j['g1'] + ' / ' + j['g2']] += 1 / (i + 1)
        s = sum(w.values())
        return {k: v / s for k, v in w.items()}

    fg, fu, fb = fatia('all/all'), fatia('all/us'), fatia('all/br')
    linhas = ['| Subgênero | Fatia do dinheiro (mundo) | EUA | Brasil | Fatia dos jogadores | Índice dinheiro ÷ jogadores |', '|---|---|---|---|---|---|']
    for k, f in sorted(fg.items(), key=lambda x: -x[1]):
        c = ccu[k] / tot
        linhas.append(f"| {k} | {f*100:.1f}% | {fu.get(k,0)*100:.1f}% | {fb.get(k,0)*100:.1f}% | {c*100:.1f}% | {f/c if c else 0:.1f} |")
    linhas += ['', '| Posto mundial | Jogo | Online | Subgênero | Criado | Estimativa por mês |', '|---|---|---|---|---|---|']
    for i, (u, n, c) in enumerate(T['all/all'][:200]):
        j = J.get(u, {})
        linhas.append(f"| {i+1} | {n[:40]} | {c} | {j.get('g2','')} | {j.get('criado','')} | US$ {A/(i+1)/1000:,.0f} mil |")
    open(os.path.join(radar.AQUI, 'RELATORIO_DINHEIRO.md'), 'w', encoding='utf-8').write(
        '# Dinheiro por subgênero e por jogo (ranking oficial Top Earning)\n\nEstimativa: pagamento mensal ≈ US$ 14 milhões ÷ posto. Ordem de grandeza.\n\n' + '\n'.join(linhas) + '\n')
    print('ok', {k: len(v) for k, v in T.items()})


if __name__ == '__main__':
    main()
