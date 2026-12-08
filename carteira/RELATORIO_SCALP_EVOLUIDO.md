# Padrão antigo evoluído: acerto, risco-retorno e gestão de banca

935.131 negócios reais da pump.fun (gravação antiga 90 min + nova 106 min), em 4 pedaços: antiga 1ª metade, antiga 2ª metade, nova 1ª metade, nova 2ª metade (prova cega).
110.592 variações testadas (576 entradas × 192 saídas). 0,1 SOL por operação, todas as taxas, execução 1,5 s depois da decisão.
A escolha olha só os 3 primeiros pedaços (lucro em cada um e acerto ≥ 45%). O 4º pedaço é a prova cega.

Passaram na escolha: **0**. Também lucraram na prova cega: **0**.

| Regra | antiga 1ª metade | antiga 2ª metade | nova 1ª metade | nova 2ª metade (prova cega) | Ganho médio / perda média |
|---|---|---|---|---|---|

Com 5+ operações em cada pedaço: 18432 variações. Quantas lucraram em 4, 3, 2, 1 e 0 pedaços: 0, 951, 8860, 6413, 2208.

### As mais constantes

| Regra | antiga 1ª metade | antiga 2ª metade | nova 1ª metade | nova 2ª metade (prova cega) | Total: acerto / lucro / ganho médio / perda média |
|---|---|---|---|---|---|
| Nascimento ≤30s, ≥5 compradores, fluxo 20s≥2 SOL, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s | 17 / 29% / +0,426 | 10 / 40% / +0,633 | 22 / 23% / -0,265 | 8 / 38% / +0,036 | 30% / +0,831 SOL / +85,5% / -15,6% |
| Nascimento ≤30s, ≥5 compradores, fluxo 20s≥2 SOL, criador≤10%, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s | 17 / 29% / +0,426 | 10 / 40% / +0,633 | 22 / 23% / -0,265 | 8 / 38% / +0,036 | 30% / +0,831 SOL / +85,5% / -15,6% |
| Nascimento ≤30s, ≥5 compradores, compras≥60%, maior compra≤30% do volume, nota≥55 | alvo +12% (vende metade, resto corre), stop −20%, até 60s | 24 / 33% / +0,410 | 13 / 38% / +0,680 | 23 / 22% / -0,263 | 8 / 38% / +0,001 | 31% / +0,828 SOL / +74,5% / -15,7% |
| Nascimento ≤30s, ≥5 compradores, compras≥60%, criador≤10%, maior compra≤30% do volume, nota≥55 | alvo +12% (vende metade, resto corre), stop −20%, até 60s | 24 / 33% / +0,410 | 13 / 38% / +0,680 | 23 / 22% / -0,263 | 8 / 38% / +0,001 | 31% / +0,828 SOL / +74,5% / -15,7% |
| Nascimento ≤60s, ≥5 compradores, fluxo 20s≥2 SOL, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s | 17 / 29% / +0,426 | 10 / 40% / +0,633 | 22 / 23% / -0,265 | 9 / 33% / +0,033 | 29% / +0,828 SOL / +85,5% / -15,3% |
| Nascimento ≤60s, ≥5 compradores, fluxo 20s≥2 SOL, criador≤10%, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s | 17 / 29% / +0,426 | 10 / 40% / +0,633 | 22 / 23% / -0,265 | 9 / 33% / +0,033 | 29% / +0,828 SOL / +85,5% / -15,3% |
| Nascimento ≤30s, ≥5 compradores, fluxo 20s≥2 SOL, criador≤10%, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s | 17 / 29% / +0,425 | 12 / 33% / +0,655 | 23 / 22% / -0,281 | 12 / 33% / +0,027 | 28% / +0,825 SOL / +82,1% / -14,2% |
| Nascimento ≤60s, ≥5 compradores, fluxo 20s≥2 SOL, criador≤10%, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s | 17 / 29% / +0,425 | 12 / 33% / +0,655 | 23 / 22% / -0,281 | 12 / 33% / +0,027 | 28% / +0,825 SOL / +82,1% / -14,2% |
| Nascimento ≤30s, ≥5 compradores, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −20%, até 60s | 27 / 26% / +0,348 | 13 / 38% / +0,660 | 23 / 22% / -0,265 | 8 / 38% / +0,074 | 28% / +0,816 SOL / +82,8% / -16,5% |
| Nascimento ≤30s, ≥5 compradores, criador≤10%, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −20%, até 60s | 27 / 26% / +0,348 | 13 / 38% / +0,660 | 23 / 22% / -0,265 | 8 / 38% / +0,074 | 28% / +0,816 SOL / +82,8% / -16,5% |
| Nascimento ≤30s, ≥5 compradores, compras≥60%, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −20%, até 60s | 24 / 29% / +0,400 | 13 / 38% / +0,660 | 23 / 22% / -0,265 | 8 / 38% / +0,014 | 29% / +0,808 SOL / +79,8% / -16,4% |
| Nascimento ≤30s, ≥5 compradores, compras≥60%, criador≤10%, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −20%, até 60s | 24 / 29% / +0,400 | 13 / 38% / +0,660 | 23 / 22% / -0,265 | 8 / 38% / +0,014 | 29% / +0,808 SOL / +79,8% / -16,4% |

### Acerto de 45% ou mais no total (0 variações): as de maior lucro

| Regra | antiga 1ª metade | antiga 2ª metade | nova 1ª metade | nova 2ª metade (prova cega) | Total: acerto / lucro |
|---|---|---|---|---|---|

## Gestão de banca na regra melhor na escolha

"Nascimento ≤30s, ≥5 compradores, fluxo 20s≥2 SOL, maior compra≤30% do volume, nota≥55 | alvo +20% (vende metade, resto corre), stop −30%, até 60s", todos os 4 pedaços em ordem, banca inicial 2 SOL, no máximo 3 operações abertas.

| Gestão | Operações | Banca final | Resultado | Maior queda |
|---|---|---|---|---|
| 0,1 SOL fixo, sem regras | 57 | 2,831 SOL | +41,5% | 10,4% |
| 5% da banca | 57 | 2,799 SOL | +39,9% | 15,0% |
| 5% da banca + pausa de 10 min após 3 perdas | 43 (pulou 14) | 2,758 SOL | +37,9% | 13,8% |
| 5% da banca + pausa + para no dia se perder 15% | 23 (pulou 34) | 2,867 SOL | +43,4% | 7,8% |
| 2% da banca + pausa + para no dia se perder 10% | 42 (pulou 15) | 2,319 SOL | +16,0% | 5,7% |

Processamento: 83 s.
