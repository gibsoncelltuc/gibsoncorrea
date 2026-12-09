# Peneira de estratégias — 09/12/2026, 08:09:43 até 17:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 2 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 3 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 4 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 5 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 6 | Hype original (referência) | 64 | 23 / 41 | 36% | 49% | +8,5% / -8,2% | -0,0001 | 0,1397 | **-0,1398** | -0,043 / -0,097 | 0,141 | reprovada |
| 7 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 8 | Hype recuo raso | 68 | 18 / 50 | 26% | 47% | +8,6% / -7,7% | -0,0819 | 0,1478 | **-0,2297** | -0,129 / -0,101 | 0,231 | reprovada |
| 9 | Hype com stop móvel | 64 | 19 / 45 | 30% | 58% | +5,9% / -8,1% | -0,1147 | 0,1388 | **-0,2535** | -0,127 / -0,127 | 0,255 | reprovada |
| 10 | Recuo rápido ajustado | 79 | 29 / 50 | 37% | 45% | +22,3% / -18,2% | +0,0586 | 0,3193 | **-0,2608** | -0,175 / -0,086 | 0,261 | reprovada |
| 11 | Recuo com stop móvel | 77 | 30 / 47 | 39% | 48% | +21,5% / -20,2% | +0,0083 | 0,3104 | **-0,3021** | -0,225 / -0,077 | 0,302 | reprovada |
| 12 | Graduação | 29 | 3 / 26 | 10% | 37% | +34,0% / -19,7% | -0,2977 | 0,1117 | **-0,4095** | -0,268 / -0,141 | 0,445 | reprovada |
| 13 | Graduação com stop móvel | 85 (+1 abertas) | 27 / 58 | 32% | 60% | +9,7% / -14,5% | -0,2407 | 0,3384 | **-0,5791** | -0,303 / -0,276 | 0,579 | reprovada |
| 14 | Recuo longo com stop móvel | 57 | 10 / 47 | 18% | 33% | +43,8% / -21,9% | -0,3701 | 0,2233 | **-0,5934** | -0,383 / -0,211 | 0,593 | reprovada |
| 15 | Momento com stop móvel largo | 230 (+2 abertas) | 98 / 132 | 43% | 50% | +21,4% / -21,1% | +0,2462 | 0,9310 | **-0,6848** | -0,249 / -0,436 | 1,228 | reprovada |
| 16 | Fluxo forte curto | 129 | 23 / 106 | 18% | 44% | +12,2% / -9,7% | -0,2292 | 0,5159 | **-0,7450** | -0,443 / -0,302 | 0,745 | reprovada |
| 17 | Momento ajustado | 184 | 55 / 129 | 30% | 49% | +14,8% / -14,0% | -0,2500 | 0,7371 | **-0,9871** | -0,459 / -0,528 | 1,065 | reprovada |
| 18 | Momento com escada | 188 (+1 abertas) | 53 / 135 | 28% | 42% | +25,5% / -18,3% | -0,3707 | 0,7512 | **-1,1218** | -0,528 / -0,594 | 1,255 | reprovada |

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

