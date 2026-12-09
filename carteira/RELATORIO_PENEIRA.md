# Peneira de estratégias — 09/12/2026, 08:09:43 até 10:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 89 | 45 / 44 | 51% | 49% | +20,7% / -19,9% | +0,4208 | 0,3659 | **+0,0550** | +0,174 / -0,119 | 0,298 | positiva, mas instável/pouca amostra |
| 2 | Hype original (referência) | 21 (+1 abertas) | 7 / 14 | 33% | 50% | +8,1% / -8,2% | -0,0127 | 0,0457 | **-0,0585** | -0,016 / -0,042 | 0,062 | reprovada |
| 3 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 4 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 5 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 6 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 7 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 8 | Recuo com stop móvel | 19 | 8 / 11 | 42% | 55% | +19,0% / -23,6% | -0,0320 | 0,0760 | **-0,1080** | -0,138 / +0,030 | 0,148 | reprovada |
| 9 | Hype com stop móvel | 26 | 8 / 18 | 31% | 59% | +6,2% / -8,9% | -0,0541 | 0,0563 | **-0,1105** | -0,015 / -0,095 | 0,110 | reprovada |
| 10 | Recuo rápido ajustado | 20 | 6 / 14 | 30% | 51% | +18,4% / -18,8% | -0,0735 | 0,0793 | **-0,1528** | -0,139 / -0,014 | 0,153 | reprovada |
| 11 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 12 | Hype recuo raso | 17 (+1 abertas) | 3 / 14 | 18% | 56% | +10,9% / -13,6% | -0,1219 | 0,0361 | **-0,1581** | -0,140 / -0,018 | 0,158 | reprovada |
| 13 | Graduação com stop móvel | 16 | 4 / 12 | 25% | 68% | +7,4% / -15,7% | -0,0960 | 0,0628 | **-0,1588** | -0,097 / -0,062 | 0,170 | reprovada |
| 14 | Recuo longo com stop móvel | 11 | 1 / 10 | 9% | 75% | +6,7% / -20,6% | -0,1579 | 0,0416 | **-0,1995** | -0,150 / -0,049 | 0,199 | reprovada |
| 15 | Momento ajustado | 71 | 23 / 48 | 32% | 42% | +17,0% / -12,4% | +0,0853 | 0,2876 | **-0,2022** | -0,130 / -0,073 | 0,280 | reprovada |
| 16 | Graduação | 6 | 0 / 6 | 0% | 100% | +0,0% / -37,0% | -0,2014 | 0,0207 | **-0,2221** | -0,197 / -0,025 | 0,222 | reprovada |
| 17 | Fluxo forte curto | 37 (+1 abertas) | 5 / 32 | 14% | 50% | +9,0% / -8,9% | -0,0932 | 0,1475 | **-0,2407** | -0,178 / -0,063 | 0,241 | reprovada |
| 18 | Momento com escada | 71 | 24 / 47 | 34% | 45% | +21,8% / -17,7% | -0,0233 | 0,2857 | **-0,3089** | -0,190 / -0,119 | 0,442 | reprovada |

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

