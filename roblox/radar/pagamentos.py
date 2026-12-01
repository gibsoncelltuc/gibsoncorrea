#!/usr/bin/env python3
"""Tabelas de recebimento para o criador que mora no Brasil: rotas de pagamento, Robux -> bolso e metas de jogadores.

As taxas de cada rota sao faixas: a do Tipalti e oficial (1,9% a 3% para converter); as demais sao suposicoes
marcadas no relatorio e precisam ser conferidas no portal de saque e no aplicativo do banco antes de usar.
Uso: python3 pagamentos.py  ->  RELATORIO_PAGAMENTOS.md
"""
import os
import radar, volume, bolso

# rota: (nome, taxa fixa em dolar, cambio minimo, cambio maximo, IOF, observacao)
ROTAS = [
    ('A. Transferência bancária local em reais (Tipalti converte)', 5, .019, .030, .0038, 'Oficial: 1,9% a 3% de câmbio; chega em 3 dias úteis. Taxa fixa é suposição'),
    ('B. Wire em reais (Tipalti converte)', 20, .019, .030, .0038, 'Mesmo câmbio; chega em até 1 dia útil; mínimo de US$ 25. Taxa fixa é suposição'),
    ('C. Wire em dólar para banco brasileiro (o banco converte)', 26, .010, .040, .0038, 'Spread e tarifa mudam de banco para banco. Suposição'),
    ('D. Dólar para conta internacional no seu nome, convertendo depois', 1, .010, .020, .0038, 'Depende de o portal aceitar conta dos EUA para quem mora no Brasil. Suposição'),
    ('E. PayPal', 1, .035, .099, 0.0, '3,5% de câmbio; até 9,9% se entrar como venda internacional'),
]
NICHOS = [('Magnata', 10e3), ('Incremental', 8e3), ('"Crie um…"', 14e3), ('Boneco de pano com luta ou poderes', 14e3),
          ('Defesa de torre', 23e3), ('Sobrevivência animal', 28e3), ('Boneco de pano livre (playground)', 3e3)]


def main():
    c = bolso.CAMBIO
    L = ['# Recebimento no Brasil: tabelas\n', f'Dólar a R$ {c:.2f}'.replace('.', ',') + ' (30/11/2026). Pessoa física, jogo mundial (55% das vendas a jogadores dos EUA). Valores por mês.\n',
         '## 1. Quanto chega por rota\n',
         '| Rota | Bruto US$ 1.000 | Bruto US$ 5.000 | Bruto US$ 55.000 | Custo de câmbio e taxas | Observação |', '|---|---|---|---|---|---|']
    for nome, fixa, lo, hi, iof, ob in ROTAS:
        cel = []
        for g in (1000, 5000, 55000):
            a = bolso.pessoa_fisica(g, taxa_fixa=fixa, fx=hi, iof=iof)['bolso_brl']
            b = bolso.pessoa_fisica(g, taxa_fixa=fixa, fx=lo, iof=iof)['bolso_brl']
            cel.append(f"{bolso.brl(a)} a {bolso.brl(b)}")
        custo = f"{(lo+iof)*100:.1f}% a {(hi+iof)*100:.1f}%".replace('.', ',') + f" + US$ {fixa}"
        L.append(f"| {nome} | {cel[0]} | {cel[1]} | {cel[2]} | {custo} | {ob} |")
    L += ['', 'O imposto (retenção dos EUA e carnê-leão) é o mesmo em todas as rotas. Só mudam o câmbio e as taxas.', '',
          '## 2. De Robux ganhos até o bolso\n', '| Robux ganhos no mês | Bruto no saque | No bolso | % do bruto |', '|---|---|---|---|']
    for r in (30000, 100000, 263158, 500000, 1000000, 5000000, 10000000, 50000000):
        g = r * bolso.DEVEX
        b = bolso.pessoa_fisica(g)
        L.append(f"| {r:,}".replace(',', '.') + f" | {bolso.us(g)} | {bolso.us(b['bolso_usd'])} = {bolso.brl(b['bolso_brl'])} | {bolso.pc(b['pct'])} |")
    L += ['', 'Saque mínimo: 30.000 Robux. Um saque concluído por mês.', '',
          '## 3. Quantos jogadores simultâneos para cada meta de bolso\n',
          'Usa a média do nicho (dólar bruto por 1.000 jogadores simultâneos). É média com os líderes dentro; um jogo novo costuma ficar abaixo.\n',
          '| Nicho | Cada 1.000 jogadores valem | R$ 5 mil por mês | R$ 20 mil por mês | R$ 100 mil por mês |', '|---|---|---|---|---|']
    metas = [5000, 20000, 100000]
    brutos = [bolso.bruto_para(m) for m in metas]
    for nome, pm in NICHOS:
        L.append(f"| {nome} | {volume.us(pm)} | " + ' | '.join(f"{g/pm*1000:,.0f} jogadores".replace(',', '.') for g in brutos) + ' |')
    L.append('\nBruto necessário: ' + '; '.join(f"{bolso.brl(m)} no bolso pede {bolso.us(g)} brutos" for m, g in zip(metas, brutos)) + '.')
    open(os.path.join(radar.AQUI, 'RELATORIO_PAGAMENTOS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
