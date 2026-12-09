# Peneira de estratégias — 09/12/2026, 08:09:43 até 08:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Momento com stop móvel largo | 13 (+3 abertas) | 7 / 6 | 54% | 41% | +27,1% / -18,6% | +0,1328 | 0,0547 | **+0,0781** | +0,122 / -0,044 | 0,052 | positiva, mas instável/pouca amostra |
| 2 | Momento com escada | 13 (+3 abertas) | 6 / 7 | 46% | 35% | +33,2% / -17,5% | +0,1315 | 0,0546 | **+0,0768** | +0,114 / -0,037 | 0,058 | positiva, mas instável/pouca amostra |
| 3 | Graduação | 0 | 0 / 0 | 0% | - | +0,0% / 0,0% | +0,0000 | 0,0000 | **+0,0000** | +0,000 / +0,000 | 0,000 | não operou |
| 4 | Hype original (referência) | 0 | 0 / 0 | 0% | - | +0,0% / 0,0% | +0,0000 | 0,0000 | **+0,0000** | +0,000 / +0,000 | 0,000 | não operou |
| 5 | Hype com stop móvel | 1 | 0 / 1 | 0% | 100% | +0,0% / -2,3% | -0,0001 | 0,0022 | **-0,0023** | +0,000 / -0,002 | 0,002 | reprovada |
| 6 | Graduação com stop móvel | 4 | 2 / 2 | 50% | 56% | +9,0% / -11,4% | +0,0115 | 0,0163 | **-0,0048** | -0,004 / -0,001 | 0,022 | reprovada |
| 7 | Momento ajustado | 11 | 5 / 6 | 45% | 48% | +14,4% / -13,1% | +0,0384 | 0,0450 | **-0,0066** | +0,000 / -0,007 | 0,025 | reprovada |
| 8 | Fluxo forte curto | 8 | 1 / 7 | 13% | 31% | +17,0% / -7,6% | -0,0044 | 0,0322 | **-0,0365** | -0,021 / -0,015 | 0,037 | reprovada |
| 9 | Nascimento evoluído sem saída do criador | 3 | 0 / 3 | 0% | 100% | +0,0% / -13,6% | -0,0291 | 0,0116 | **-0,0407** | -0,023 / -0,018 | 0,041 | reprovada |
| 10 | Nascimento com criador limpo | 3 | 0 / 3 | 0% | 100% | +0,0% / -13,6% | -0,0291 | 0,0116 | **-0,0407** | -0,023 / -0,018 | 0,041 | reprovada |
| 11 | Controle (compra qualquer lançamento) | 10 | 4 / 6 | 40% | 48% | +32,5% / -30,3% | -0,0116 | 0,0401 | **-0,0517** | -0,001 / -0,050 | 0,073 | reprovada |
| 12 | Nascimento ajustado | 2 | 0 / 2 | 0% | 100% | +0,0% / -26,8% | -0,0463 | 0,0073 | **-0,0536** | +0,000 / -0,054 | 0,054 | reprovada |
| 13 | Recuo rápido ajustado | 3 | 0 / 3 | 0% | 100% | +0,0% / -18,4% | -0,0440 | 0,0113 | **-0,0553** | +0,000 / -0,055 | 0,055 | reprovada |
| 14 | Recuo longo com stop móvel | 3 | 0 / 3 | 0% | 100% | +0,0% / -18,4% | -0,0440 | 0,0113 | **-0,0553** | +0,000 / -0,055 | 0,055 | reprovada |
| 15 | Recuo com stop móvel | 3 | 0 / 3 | 0% | 100% | +0,0% / -22,3% | -0,0558 | 0,0111 | **-0,0669** | -0,033 / -0,034 | 0,067 | reprovada |
| 16 | Sniper paciente | 4 | 0 / 4 | 0% | 100% | +0,0% / -23,9% | -0,0811 | 0,0147 | **-0,0958** | -0,078 / -0,017 | 0,096 | reprovada |
| 17 | Hype recuo raso | 3 | 0 / 3 | 0% | 100% | +0,0% / -37,1% | -0,1056 | 0,0057 | **-0,1113** | -0,011 / -0,100 | 0,111 | reprovada |
| 18 | Nascimento evoluído (original, referência) | 3 | 0 / 3 | 0% | 100% | +0,0% / -38,2% | -0,1044 | 0,0103 | **-0,1147** | +0,000 / -0,115 | 0,115 | reprovada |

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

