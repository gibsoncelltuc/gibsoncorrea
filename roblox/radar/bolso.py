#!/usr/bin/env python3
"""Do dolar bruto do saque (DevEx) ate o dinheiro no bolso do criador brasileiro, em dolar e em real.

Entrada: o valor bruto por mes que o Roblox paga (nos relatorios, a estimativa US$ 14 mi / posicao).
Saida: quanto sobra depois de retencao dos EUA, taxas da Tipalti, cambio e imposto no Brasil,
em dois caminhos: pessoa fisica (carne-leao) e empresa no Simples Nacional.

Regras usadas (conferidas em 01/12/2026; fontes em LACUNAS_ROBLOX.md):
- Roblox: saque e royalty; retencao de 30% so sobre a parte vendida a jogadores dos EUA (Brasil nao tem tratado).
- Tipalti: taxa fixa por saque + 1,9% a 3% para converter em moeda local.
- Pessoa fisica: carne-leao pela tabela mensal de 2026, desconto simplificado, redutor da Lei 15.270/2025,
  e o imposto retido nos EUA abate o imposto brasileiro (reciprocidade, AD SRF 28/2000), ate o limite dele.
- Empresa no Simples (ate R$ 4,8 mi/ano de exportacao): Anexo III com fator R >= 28% ou Anexo V, sem PIS, Cofins e ISS
  na exportacao; a retencao dos EUA nao abate nada; lucro acima de R$ 50 mil/mes por socio tem 10% na fonte.
Nao e parecer contabil. Uso: python3 bolso.py [valor_bruto_em_dolar ...]
"""
import json, os, sys
import radar

CAMBIO = 5.57            # dolar comercial, fechamento de 30/11/2026
DEVEX = 0.0038           # dolar por Robux no saque
EUA_GLOBAL = 0.55        # parte das vendas a jogadores dos EUA num jogo mundial (EUA+Canada = 57% da receita do Roblox em 2026)
EUA_BRASIL = 0.05        # idem num jogo de publico brasileiro
RET_EUA = 0.30
TAXA_FIXA = 5.0          # dolar por saque (transferencia local pela Tipalti; wire custa mais). Conferir no portal
FX_TIPALTI = 0.025       # meio da faixa oficial de 1,9% a 3%
IOF_PF, IOF_PJ = 0.0038, 0.0
SIMPLIFICADO = 607.20
SAL_MIN, INSS_TETO = 1621.00, 932.31
CONTADOR = 450.0         # reais por mes, empresa no Simples
LIMITE_SIMPLES = 4.8e6

TABELA = [(2428.80, 0, 0), (2826.65, .075, 182.16), (3751.05, .15, 394.16), (4664.68, .225, 675.49), (9e18, .275, 908.73)]
ANEXO3 = [(180e3, .06, 0), (360e3, .112, 9360), (720e3, .135, 17640), (1.8e6, .16, 35640), (3.6e6, .21, 125640), (4.8e6, .33, 648000)]
ANEXO5 = [(180e3, .155, 0), (360e3, .18, 4500), (720e3, .195, 9900), (1.8e6, .205, 17100), (3.6e6, .23, 62100), (4.8e6, .305, 540000)]
# parte do DAS que e PIS + Cofins + ISS (nao se paga na exportacao), por faixa
FORA3 = [.4910, .4910, .4910, .4910, None, .1950]
FORA5 = [.3115, .3415, .3715, .4015, .4065, .2000]


def irpf_mensal(rend, deducao=None):
    """Imposto mensal de 2026 sobre rendimento tributavel `rend` (reais), ja com o redutor da Lei 15.270."""
    base = max(rend - (SIMPLIFICADO if deducao is None else max(deducao, SIMPLIFICADO)), 0)
    for teto, aliq, ded in TABELA:
        if base <= teto:
            ir = max(base * aliq - ded, 0)
            break
    if rend <= 5000:
        ir = max(ir - 312.89, 0)
    elif rend <= 7350:
        ir = max(ir - max(978.62 - 0.133145 * rend, 0), 0)
    return ir


def pessoa_fisica(bruto, eua=EUA_GLOBAL, cambio=CAMBIO, taxa_fixa=TAXA_FIXA, fx=FX_TIPALTI, iof=IOF_PF):
    ret = bruto * eua * RET_EUA
    rend = bruto * cambio
    ir_br = irpf_mensal(rend)
    credito = min(ret * cambio, ir_br)
    darf = ir_br - credito
    entra = max(bruto - ret - taxa_fixa, 0) * cambio * (1 - fx - iof)
    bolso = entra - darf
    return dict(bruto=bruto, ret_eua=ret, taxas=bruto * cambio - ret * cambio - entra, ir_br=ir_br, darf=darf,
                perdido_eua=ret * cambio - credito, bolso_brl=bolso, bolso_usd=bolso / cambio, pct=bolso / rend if rend else 0)


def _das(receita_mes, tabela, fora):
    rbt = receita_mes * 12
    for i, (teto, aliq, ded) in enumerate(tabela):
        if rbt <= teto:
            ef = (rbt * aliq - ded) / rbt
            if fora[i] is None:                      # 5a faixa do Anexo III: ISS limitado a 5%
                ef_exp = (ef - .05) * (1 - .2346) if ef > .1492537 else ef * (1 - .4910)
            else:
                ef_exp = ef * (1 - fora[i])
            return receita_mes * ef_exp, ef_exp
    return None, None


def empresa_simples(bruto, eua=EUA_GLOBAL, cambio=CAMBIO):
    """Melhor resultado entre Anexo III (pro-labore de 28% da receita) e Anexo V (pro-labore de 1 salario minimo)."""
    receita = bruto * cambio
    if receita * 12 > LIMITE_SIMPLES:
        return None
    ret = bruto * eua * RET_EUA
    caixa = max(bruto - ret - TAXA_FIXA, 0) * cambio * (1 - FX_TIPALTI - IOF_PJ)
    melhor = None
    for nome, tabela, fora, prolabore in (('Anexo III', ANEXO3, FORA3, max(.28 * receita, SAL_MIN)), ('Anexo V', ANEXO5, FORA5, SAL_MIN)):
        das, ef = _das(receita, tabela, fora)
        inss = min(prolabore * .11, INSS_TETO)
        ir_pl = irpf_mensal(prolabore, inss)
        lucro = caixa - das - CONTADOR - prolabore
        if lucro < 0:
            prolabore_ok, lucro = prolabore + lucro, 0
        else:
            prolabore_ok = prolabore
        irrf = lucro * .10 if lucro > 50000 else 0
        ano = 12 * (prolabore_ok + lucro)             # imposto minimo anual das altas rendas
        minimo = 0 if ano <= 600e3 else min(ano / 60000 - 10, 10) / 100 * ano
        extra = max(minimo - 12 * (ir_pl + irrf), 0) / 12
        bolso = prolabore_ok - inss - ir_pl + lucro - irrf - extra
        r = dict(bruto=bruto, regime=nome, ret_eua=ret, das=das, das_pct=ef, prolabore=prolabore_ok, inss=inss, ir_prolabore=ir_pl,
                 dividendos=lucro, irrf_div=irrf, minimo_extra=extra, bolso_brl=bolso, bolso_usd=bolso / cambio, pct=bolso / receita)
        if melhor is None or bolso > melhor['bolso_brl']:
            melhor = r
    return melhor


def bruto_para(meta_brl, eua=EUA_GLOBAL):
    """Bruto em dolar por mes que deixa `meta_brl` reais no bolso da pessoa fisica (busca binaria)."""
    a, b = 0.0, 5e6
    for _ in range(60):
        m = (a + b) / 2
        if pessoa_fisica(m, eua)['bolso_brl'] < meta_brl:
            a = m
        else:
            b = m
    return b


def us(v):
    return 'US$ ' + (f"{v/1e6:.2f} mi".replace('.', ',') if v >= 1e6 else f"{v:,.0f}".replace(',', '.'))


def brl(v):
    return 'R$ ' + (f"{v/1e6:.2f} mi".replace('.', ',') if v >= 1e6 else f"{v:,.0f}".replace(',', '.'))


def pc(v):
    return f"{v*100:.0f}%"


def linha(rotulo, bruto, eua):
    pf, pj = pessoa_fisica(bruto, eua), empresa_simples(bruto, eua)
    e = f"{us(pj['bolso_usd'])} = {brl(pj['bolso_brl'])} ({pc(pj['pct'])}, {pj['regime']})" if pj else 'fora do Simples (acima de R$ 4,8 mi/ano)'
    return f"| {rotulo} | {us(bruto)} | **{us(pf['bolso_usd'])} = {brl(pf['bolso_brl'])}** ({pc(pf['pct'])}) | {e} |"


def main():
    if len(sys.argv) > 1:
        for a in sys.argv[1:]:
            g = float(a)
            for nome, eua in (('jogo mundial', EUA_GLOBAL), ('jogo de publico brasileiro', EUA_BRASIL)):
                pf, pj = pessoa_fisica(g, eua), empresa_simples(g, eua)
                print(f"{us(g)}/mes, {nome}: pessoa fisica {us(pf['bolso_usd'])} = {brl(pf['bolso_brl'])} ({pc(pf['pct'])})"
                      + (f" | empresa {us(pj['bolso_usd'])} = {brl(pj['bolso_brl'])} ({pc(pj['pct'])}, {pj['regime']})" if pj else ' | empresa: fora do Simples'))
        return
    cab = ['| Caso | Bruto por mês (o que o Roblox paga) | No bolso, pessoa física | No bolso, empresa no Simples |', '|---|---|---|---|']
    L = ['# No bolso do criador: do dólar bruto ao real líquido\n',
         f'Dólar a R$ {CAMBIO:.2f} (fechamento de 30/11/2026).'.replace('.', ',', 1) + f' Valores por mês. O bruto é a estimativa US$ 14 milhões ÷ posição, que pode errar em 50%. '
         'A conta do bruto até o bolso segue as regras de dezembro de 2026; não é parecer contábil.\n',
         f'Jogo mundial: {pc(EUA_GLOBAL)} das vendas a jogadores dos EUA. Jogo de público brasileiro: {pc(EUA_BRASIL)}.\n',
         '## 0. De cada dólar que o jogador gasta\n',
         '| Passo | Compra no celular | Compra no site ou com cartão-presente |', '|---|---|---|',
         '| US$ 1 vira | 80 Robux | 100 Robux |',
         '| O criador fica com 70% | 56 Robux | 70 Robux |',
         f'| Saque a US$ {DEVEX} por Robux (bruto) | US$ {56*DEVEX:.2f} | US$ {70*DEVEX:.2f} |'.replace('.', ','),
         f'| No bolso, pessoa física, jogo mundial ({pc(pessoa_fisica(55000)["pct"])} do bruto) | US$ {56*DEVEX*pessoa_fisica(55000)["pct"]:.2f} | US$ {70*DEVEX*pessoa_fisica(55000)["pct"]:.2f} |'.replace('.', ','),
         '',
         'Gasto de jogador dos EUA com 18+ verificado é sacado a US$ 0,0054 por Robux (42% a mais).\n',
         '## 1. Jogo mundial (frente internacional)\n'] + cab
    for rot, g in [('Jogo pequeno', 500), ('Jogo pequeno', 1000), ('Jogo pequeno', 3000), ('Jogo médio', 5000), ('Jogo médio', 10000),
                   ('478ª posição do ranking mundial', 29289), ('Mediana do jogo novo de magnata ou incremental que entrou', 55000),
                   ('Mediana de pescar', 62000), ('Mediana de "jogue X para…"', 76000), ('100ª posição mundial', 140000),
                   ('Mediana de "crie um…"', 177000), ('20ª posição mundial (meta de top 20)', 700000)]:
        L.append(linha(rot, g, EUA_GLOBAL))
    L += ['', 'Empresa: conta com todo o lucro distribuído ao dono. Acima de R$ 50 mil de lucro por mês, entram 10% na fonte sobre o total.',
          '', '## 2. Jogo de público brasileiro (frente brasileira)\n'] + cab
    for rot, g in [('388ª do Brasil (Adedonha)', 2000), ('148ª do Brasil', 5000), ('100ª do Brasil (Roube um Brasil)', 8000),
                   ('60ª do Brasil (ARRANCADA)', 13000), ('55ª do Brasil (GRAU SP)', 14000), ('50ª do Brasil', 16000), ('11ª do Brasil', 72000)]:
        L.append(linha(rot, g, EUA_BRASIL))
    # por nicho, a partir de volume.json
    try:
        V = json.load(open(os.path.join(radar.DADOS, 'volume.json')))
        import volume
        L += ['', '## 3. Por nicho (mundo): bruto e bolso da pessoa física\n',
              '| Subgênero | Por jogo, sem o líder: bruto | No bolso | Jogos novos que entraram | Mediana deles: bruto | No bolso |', '|---|---|---|---|---|---|']
        for g, m in sorted(V['mundo'].items(), key=lambda x: -x[1]['vol']):
            if m['vol'] < 6e5:
                continue
            a, b = pessoa_fisica(m['sem_lider']), pessoa_fisica(m['novos_med_us']) if m['novos_med_us'] else None
            L.append(f"| {volume.PT.get(g, g)} | {us(m['sem_lider'])} | {us(a['bolso_usd'])} = {brl(a['bolso_brl'])} | {m['novos_rank']} | "
                     + (f"{us(m['novos_med_us'])} | {us(b['bolso_usd'])} = {brl(b['bolso_brl'])} |" if b else '— | — |'))
    except FileNotFoundError:
        pass
    ex = pessoa_fisica(55000)
    L += ['', '## 4. A conta aberta de um caso (US$ 55 mil brutos, jogo mundial, pessoa física)\n',
          '| Passo | Valor |', '|---|---|',
          f"| Bruto pago pelo Roblox | {us(55000)} = {brl(55000*CAMBIO)} |",
          f"| Retenção nos EUA (30% sobre 55%) | − {us(ex['ret_eua'])} = − {brl(ex['ret_eua']*CAMBIO)} |",
          f"| Taxa da Tipalti, câmbio e IOF | − {brl(ex['taxas'])} |",
          f"| Imposto de renda no Brasil (tabela) | {brl(ex['ir_br'])} |",
          f"| Abatimento do imposto pago nos EUA | − {brl(ex['ir_br']-ex['darf'])} |",
          f"| Carnê-leão a pagar | − {brl(ex['darf'])} |",
          f"| **No bolso** | **{us(ex['bolso_usd'])} = {brl(ex['bolso_brl'])} ({pc(ex['pct'])})** |"]
    open(os.path.join(radar.AQUI, 'RELATORIO_BOLSO.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
