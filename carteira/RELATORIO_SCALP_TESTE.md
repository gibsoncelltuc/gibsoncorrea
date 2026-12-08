# Teste das regras de scalp em negócios reais da pump.fun

505.341 negócios reais de 4.515 moedas em 90 minutos. 3996 regras testadas (111 entradas × 36 saídas).
Cada operação: 0.1 SOL, taxas da pump.fun 1,25% + PumpPortal 0,5% por lado + 0.0003 SOL de prioridade, entrada e saída executadas 1.5 s depois da decisão.

No treino (60% iniciais): **550** regras com lucro e pelo menos 8 operações, de 3996. Das melhores, como foram nos 40% finais que não viram:

| Entrada | Saída | Treino: ops / acerto / lucro | Validação: ops / acerto / lucro |
|---|---|---|---|
| recuo −30% depois de +30% (≥10 compradores) nota≥70 | alvo +40% stop −20% até 60s | 11 / 64% / 0,420 SOL | 1 / 0% / **-0,016 SOL** |
| recuo −30% depois de +30% (≥30 compradores) nota≥70 | alvo +40% stop −20% até 60s | 11 / 64% / 0,420 SOL | 1 / 0% / **-0,016 SOL** |
| recuo −30% depois de +30% (≥30 compradores) nota≥55 | alvo +40% stop −20% até 60s | 28 / 46% / 0,474 SOL | 4 / 0% / **-0,084 SOL** |
| recuo −30% depois de +30% (≥30 compradores) nota≥55 | alvo +40% stop −20% até 180s | 28 / 46% / 0,469 SOL | 4 / 0% / **-0,084 SOL** |
| recuo −30% depois de +30% (≥10 compradores) nota≥70 | alvo +40% stop −20% até 180s | 11 / 64% / 0,408 SOL | 1 / 0% / **-0,016 SOL** |
| recuo −30% depois de +30% (≥30 compradores) nota≥70 | alvo +40% stop −20% até 180s | 11 / 64% / 0,408 SOL | 1 / 0% / **-0,016 SOL** |
| recuo −30% depois de +80% (≥30 compradores) nota≥55 | alvo +40% stop −20% até 180s | 22 / 45% / 0,414 SOL | 3 / 0% / **-0,052 SOL** |
| recuo −30% depois de +30% (≥10 compradores) nota≥70 | alvo +40% stop −10% até 60s | 11 / 55% / 0,375 SOL | 1 / 0% / **-0,011 SOL** |
| recuo −30% depois de +30% (≥30 compradores) nota≥70 | alvo +40% stop −10% até 60s | 11 / 55% / 0,375 SOL | 1 / 0% / **-0,011 SOL** |
| recuo −30% depois de +80% (≥30 compradores) nota≥55 | alvo +40% stop −20% até 60s | 22 / 45% / 0,405 SOL | 3 / 0% / **-0,052 SOL** |
| recuo −30% depois de +30% (≥10 compradores) nota≥70 | alvo +40% stop −10% até 180s | 11 / 55% / 0,363 SOL | 1 / 0% / **-0,011 SOL** |
| recuo −30% depois de +30% (≥30 compradores) nota≥70 | alvo +40% stop −10% até 180s | 11 / 55% / 0,363 SOL | 1 / 0% / **-0,011 SOL** |
| recuo −30% depois de +80% (≥10 compradores) nota≥55 | alvo +40% stop −20% até 180s | 23 / 39% / 0,395 SOL | 3 / 0% / **-0,052 SOL** |
| recuo −30% depois de +80% (≥10 compradores) nota≥55 | alvo +40% stop −20% até 60s | 23 / 39% / 0,387 SOL | 3 / 0% / **-0,052 SOL** |
| recuo −30% depois de +80% (≥10 compradores) nota≥70 | alvo +40% stop −20% até 180s | 8 / 63% / 0,328 SOL | 1 / 0% / **-0,016 SOL** |

Regras que lucraram **nos dois pedaços** (treino e validação): **32** de 3996.

| Entrada | Saída | Treino: ops / acerto / lucro médio | Validação: ops / acerto / lucro médio |
|---|---|---|---|
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +40% stop −20% até 180s | 41 / 29% / 3,1% | 7 / 57% / **4,1%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +10% stop −20% até 180s | 41 / 46% / 3,2% | 7 / 57% / **2,8%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +10% stop −20% até 60s | 41 / 44% / 2,8% | 7 / 57% / **5,1%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +40% stop −20% até 60s | 41 / 27% / 2,3% | 7 / 57% / **6,3%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +5% stop −20% até 20s | 18 / 22% / 2,2% | 8 / 50% / **44,4%** |
| recuo −10% depois de +30% (≥30 compradores) nota≥55 | alvo +40% stop −20% até 180s | 44 / 25% / 1,9% | 6 / 67% / **10,6%** |
| cedo ≤90s com ≥8 compradores nota≥55 | alvo +5% stop −20% até 20s | 19 / 21% / 1,9% | 11 / 36% / **30,0%** |
| cedo ≤240s com ≥8 compradores nota≥55 | alvo +5% stop −20% até 20s | 19 / 21% / 1,9% | 12 / 33% / **26,1%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +5% stop −20% até 180s | 41 / 46% / 1,8% | 7 / 57% / **3,1%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +5% stop −20% até 60s | 41 / 41% / 1,1% | 7 / 57% / **5,3%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +5% stop −20% até 60s | 18 / 22% / 1,0% | 8 / 50% / **43,3%** |
| cedo ≤90s com ≥8 compradores nota≥55 | alvo +5% stop −20% até 60s | 19 / 21% / 0,7% | 11 / 36% / **29,1%** |
| cedo ≤240s com ≥8 compradores nota≥55 | alvo +5% stop −20% até 60s | 19 / 21% / 0,7% | 12 / 33% / **25,3%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +20% stop −20% até 180s | 41 / 39% / 0,6% | 7 / 57% / **3,8%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +20% stop −10% até 20s | 18 / 17% / 0,5% | 8 / 38% / **3,0%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +40% stop −10% até 20s | 18 / 17% / 0,5% | 8 / 38% / **3,0%** |
| recuo −20% depois de +30% (≥10 compradores) nota≥55 | alvo +5% stop −20% até 20s | 41 / 39% / 1,3% | 7 / 43% / **0,4%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +20% stop −10% até 60s | 18 / 17% / 0,4% | 8 / 50% / **5,4%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +40% stop −10% até 60s | 18 / 17% / 0,4% | 8 / 50% / **5,4%** |
| cedo ≤30s com ≥8 compradores nota≥55 | alvo +10% stop −10% até 20s | 18 / 22% / 0,3% | 8 / 50% / **3,8%** |

Por tipo de entrada (validação):
- Momento (comprar depois que sobe): 11% das regras deste tipo lucraram na validação (média -0,884 SOL)
- Recuo (comprar a queda depois de alta forte): 11% das regras deste tipo lucraram na validação (média -0,374 SOL)
- Cedo (entrar logo depois do nascimento): 33% das regras deste tipo lucraram na validação (média 0,048 SOL)
- Reta final (perto de ir para a corretora): 26% das regras deste tipo lucraram na validação (média -0,131 SOL)
- Com a nota do analista ≥ 55: 28% das regras deste tipo lucraram na validação (média -0,001 SOL)
- Sem usar o analista: 12% das regras deste tipo lucraram na validação (média -0,730 SOL)

Processamento: 16 s.