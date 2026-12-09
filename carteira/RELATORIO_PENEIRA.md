# Peneira de estratégias — 09/12/2026, 08:09:43 até 15:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 2 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 3 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 4 | Hype original (referência) | 49 | 19 / 30 | 39% | 49% | +8,7% / -8,4% | +0,0209 | 0,1071 | **-0,0863** | -0,082 / -0,004 | 0,089 | reprovada |
| 5 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 6 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 7 | Recuo rápido ajustado | 68 | 27 / 41 | 40% | 44% | +22,7% / -17,8% | +0,1570 | 0,2767 | **-0,1197** | -0,139 / +0,019 | 0,208 | reprovada |
| 8 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 9 | Recuo com stop móvel | 63 | 25 / 38 | 40% | 46% | +22,8% / -19,7% | +0,0788 | 0,2552 | **-0,1764** | -0,204 / +0,027 | 0,261 | reprovada |
| 10 | Hype recuo raso | 55 | 15 / 40 | 27% | 47% | +9,1% / -8,0% | -0,0660 | 0,1195 | **-0,1855** | -0,149 / -0,037 | 0,186 | reprovada |
| 11 | Hype com stop móvel | 53 | 17 / 36 | 32% | 58% | +6,1% / -8,4% | -0,0847 | 0,1150 | **-0,1997** | -0,134 / -0,066 | 0,200 | reprovada |
| 12 | Graduação | 21 | 1 / 20 | 5% | 45% | +26,3% / -21,5% | -0,3251 | 0,0790 | **-0,4041** | -0,258 / -0,146 | 0,404 | reprovada |
| 13 | Recuo longo com stop móvel | 44 | 7 / 37 | 16% | 28% | +53,2% / -21,1% | -0,2348 | 0,1733 | **-0,4081** | -0,361 / -0,047 | 0,521 | reprovada |
| 14 | Graduação com stop móvel | 72 (+1 abertas) | 24 / 48 | 33% | 64% | +8,4% / -14,7% | -0,2185 | 0,2864 | **-0,5049** | -0,233 / -0,272 | 0,531 | reprovada |
| 15 | Fluxo forte curto | 105 | 18 / 87 | 17% | 45% | +12,3% / -9,9% | -0,2230 | 0,4193 | **-0,6423** | -0,378 / -0,264 | 0,642 | reprovada |
| 16 | Momento com stop móvel largo | 196 | 83 / 113 | 42% | 52% | +20,1% / -21,4% | +0,0319 | 0,7903 | **-0,7584** | -0,109 / -0,649 | 1,112 | reprovada |
| 17 | Momento ajustado | 156 (+2 abertas) | 46 / 110 | 29% | 48% | +15,0% / -14,0% | -0,2287 | 0,6247 | **-0,8534** | -0,339 / -0,514 | 0,950 | reprovada |
| 18 | Momento com escada | 160 (+2 abertas) | 46 / 114 | 29% | 42% | +25,4% / -18,4% | -0,2899 | 0,6397 | **-0,9296** | -0,440 / -0,490 | 1,062 | reprovada |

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

