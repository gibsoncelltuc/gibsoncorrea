# Peneira de estratégias — 09/12/2026, 08:09:43 até 10:04:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 85 | 45 / 40 | 53% | 50% | +20,7% / -20,4% | +0,4674 | 0,3505 | **+0,1168** | +0,318 / -0,201 | 0,264 | positiva, mas instável/pouca amostra |
| 2 | Hype original (referência) | 16 (+1 abertas) | 4 / 12 | 25% | 46% | +9,5% / -8,1% | -0,0248 | 0,0347 | **-0,0595** | -0,008 / -0,051 | 0,062 | reprovada |
| 3 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 4 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 6 | Recuo com stop móvel | 18 | 8 / 10 | 44% | 56% | +19,0% / -24,4% | -0,0201 | 0,0722 | **-0,0923** | -0,087 / -0,005 | 0,148 | reprovada |
| 7 | Hype com stop móvel | 20 | 5 / 15 | 25% | 56% | +6,8% / -8,8% | -0,0552 | 0,0432 | **-0,0984** | -0,017 / -0,081 | 0,098 | reprovada |
| 8 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 9 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 10 | Recuo rápido ajustado | 19 | 6 / 13 | 32% | 51% | +18,4% / -19,2% | -0,0637 | 0,0755 | **-0,1392** | -0,114 / -0,025 | 0,152 | reprovada |
| 11 | Hype recuo raso | 15 | 3 / 12 | 20% | 57% | +10,9% / -14,7% | -0,1113 | 0,0319 | **-0,1432** | -0,130 / -0,014 | 0,143 | reprovada |
| 12 | Graduação com stop móvel | 13 | 2 / 11 | 15% | 64% | +9,0% / -15,8% | -0,1052 | 0,0506 | **-0,1557** | -0,066 / -0,089 | 0,156 | reprovada |
| 13 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 14 | Momento ajustado | 69 | 23 / 46 | 33% | 42% | +17,0% / -12,4% | +0,0986 | 0,2797 | **-0,1811** | -0,076 / -0,105 | 0,259 | reprovada |
| 15 | Recuo longo com stop móvel | 10 | 1 / 9 | 10% | 76% | +6,7% / -21,2% | -0,1460 | 0,0378 | **-0,1838** | -0,107 / -0,076 | 0,191 | reprovada |
| 16 | Graduação | 5 | 0 / 5 | 0% | 100% | +0,0% / -41,7% | -0,1916 | 0,0169 | **-0,2084** | -0,111 / -0,098 | 0,208 | reprovada |
| 17 | Fluxo forte curto | 35 | 5 / 30 | 14% | 50% | +9,0% / -9,0% | -0,0842 | 0,1396 | **-0,2238** | -0,119 / -0,105 | 0,224 | reprovada |
| 18 | Momento com escada | 67 | 24 / 43 | 36% | 45% | +21,8% / -18,1% | +0,0140 | 0,2702 | **-0,2562** | -0,042 / -0,214 | 0,432 | reprovada |

## O que cada estratégia faz

- **Sniper paciente** — até 2 min de vida e valor ainda perto do piso (≤ 40 SOL); alvo +25%, stop −8%, stop móvel 10% depois de +10%, até 5 min; não sai só porque o criador vendeu
- **Graduação** — moeda já com 250–385 SOL de valor na curva (70–95% do caminho para se formar), +1 SOL líquido em 30 s; alvo +25%, stop −10%, até 10 min
- **Graduação com stop móvel** — curva com 180–385 SOL, +2 SOL líquido em 30 s; stop −12%, depois de +8% sai se devolver 8% do pico, até 15 min
- **Nascimento evoluído sem saída do criador** — mesma entrada do Nascimento evoluído; metade a +8%, resto com stop no zero; NÃO sai só porque o criador vendeu; 0,1 SOL fixo
- **Nascimento com criador limpo** — mesma entrada do Nascimento evoluído, mas só se o criador tiver no máximo 5% das moedas; metade a +8%, resto stop no zero
- **Momento com escada** — compra força (15+ compras e 4+ SOL em 40 s, preço +8% a +45%); metade a +30%, resto com stop móvel de 25%; stop −15%, até 10 min
- **Momento com stop móvel largo** — mesma entrada de força; sem alvo fixo; stop −20%; depois de +15% sai se devolver 30% do pico; até 15 min
- **Fluxo forte curto** — 10+ compras e 3+ SOL em 20 s com preço só +3% a +20% (ainda não disparou); alvo +12%, stop −6%, até 2 min
- **Recuo com stop móvel** — queda de 20–30% depois de alta de 30–100%; stop −15%; depois de +10% sai se devolver 8%; até 10 min
- **Hype com stop móvel** — radar diário (morno/quente): recuo de 6–14% do topo de 15 min com compras voltando; stop −7%; depois de +4% sai se devolver 4%; até 1 h
- **Hype recuo raso** — radar diário: recuo de 3–11% do topo de 15 min com compras voltando; alvo +5%, stop −5%, até 30 min
- **Controle (compra qualquer lançamento)** — qualquer moeda aprovada com até 20 s de vida; alvo +20%, stop −20%, até 2 min — referência do acaso
- **Recuo rápido ajustado** — mesma entrada do Recuo rápido; stop mais curto (−12% em vez de −20%, a perda média era −24%), alvo +15%, até 5 min; não sai só pelo criador
- **Recuo longo com stop móvel** — mesma entrada do Recuo longo; stop −15%; depois de +20% sai se devolver 12% do pico; até 15 min
- **Nascimento ajustado** — primeiro minuto, 10+ compradores, +1 SOL líquido em 20 s; alvo +10%, stop −10% (era −20%), até 45 s
- **Nascimento evoluído (original, referência)** — exatamente o Nascimento evoluído de ontem, com 0,1 SOL fixo e sem limite do dia — para comparar com as variações
- **Hype original (referência)** — o Hype de ontem: recuo de 6–14% do topo de 15 min no radar diário; alvo +6%, stop −7%, até 15 min
- **Momento ajustado** — força de compra mais cedo (12+ compras e 3+ SOL em 30 s, preço só +5% a +25%); stop −10%; depois de +10% sai se devolver 8%; até 5 min

