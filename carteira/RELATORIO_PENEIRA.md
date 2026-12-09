# Peneira de estratégias — 09/12/2026, 08:09:43 até 09:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 72 | 37 / 35 | 51% | 48% | +23,4% / -21,8% | +0,4007 | 0,2970 | **+0,1037** | +0,353 / -0,250 | 0,250 | positiva, mas instável/pouca amostra |
| 2 | Hype original (referência) | 7 | 2 / 5 | 29% | 43% | +10,0% / -7,5% | -0,0021 | 0,0153 | **-0,0174** | -0,013 / -0,004 | 0,031 | reprovada |
| 3 | Hype com stop móvel | 8 | 2 / 6 | 25% | 49% | +6,8% / -6,6% | -0,0087 | 0,0174 | **-0,0261** | -0,016 / -0,011 | 0,030 | reprovada |
| 4 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 5 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 6 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 7 | Graduação com stop móvel | 11 | 2 / 9 | 18% | 59% | +9,0% / -12,8% | -0,0536 | 0,0434 | **-0,0970** | -0,054 / -0,043 | 0,097 | reprovada |
| 8 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 9 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 10 | Hype recuo raso | 8 (+1 abertas) | 2 / 6 | 25% | 63% | +13,9% / -23,3% | -0,0953 | 0,0167 | **-0,1120** | -0,130 / +0,018 | 0,140 | reprovada |
| 11 | Recuo com stop móvel | 12 (+2 abertas) | 4 / 8 | 33% | 56% | +21,9% / -27,4% | -0,0848 | 0,0469 | **-0,1317** | -0,102 / -0,030 | 0,138 | reprovada |
| 12 | Momento ajustado | 65 | 23 / 42 | 35% | 43% | +17,0% / -12,8% | +0,1187 | 0,2640 | **-0,1452** | +0,056 / -0,201 | 0,223 | reprovada |
| 13 | Recuo rápido ajustado | 13 (+1 abertas) | 3 / 10 | 23% | 53% | +18,7% / -20,8% | -0,1016 | 0,0506 | **-0,1522** | -0,069 / -0,083 | 0,152 | reprovada |
| 14 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 15 | Recuo longo com stop móvel | 8 | 0 / 8 | 0% | 100% | +0,0% / -21,0% | -0,1379 | 0,0299 | **-0,1677** | -0,090 / -0,078 | 0,168 | reprovada |
| 16 | Graduação | 4 | 0 / 4 | 0% | 100% | +0,0% / -49,2% | -0,1840 | 0,0130 | **-0,1969** | -0,111 / -0,086 | 0,197 | reprovada |
| 17 | Fluxo forte curto | 32 | 5 / 27 | 16% | 50% | +9,0% / -9,2% | -0,0743 | 0,1277 | **-0,2020** | -0,089 / -0,113 | 0,202 | reprovada |
| 18 | Momento com escada | 59 (+2 abertas) | 20 / 39 | 34% | 45% | +23,7% / -19,1% | -0,0343 | 0,2371 | **-0,2715** | +0,018 / -0,289 | 0,404 | reprovada |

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

