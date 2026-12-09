# Peneira de estratégias — 09/12/2026, 08:09:43 até 16:34:47 (parcial)

18 estratégias ao mesmo tempo, nas mesmas moedas, conta demo de 2 SOL cada, 0,1 SOL por operação, preços e taxas reais. Ordenado pelo lucro líquido. "Promissora" = lucro nas duas metades do período, acerto acima do mínimo para empatar e pelo menos 15 operações.

| # | Estratégia | Operações | Ganhos / perdas | Acerto | Acerto p/ empatar | Ganho médio / perda média | Bruto | Taxas | **Líquido** | 1ª metade / 2ª metade | Pior queda | Veredito |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Controle (compra qualquer lançamento) | 11 | 4 / 7 | 36% | 46% | +32,5% / -27,3% | -0,0172 | 0,0440 | **-0,0612** | -0,061 / +0,000 | 0,081 | reprovada |
| 2 | Nascimento com criador limpo | 6 | 1 / 5 | 17% | 77% | +4,1% / -14,2% | -0,0432 | 0,0234 | **-0,0666** | -0,067 / +0,000 | 0,067 | reprovada |
| 3 | Nascimento evoluído sem saída do criador | 7 | 1 / 6 | 14% | 77% | +4,1% / -13,7% | -0,0507 | 0,0273 | **-0,0780** | -0,078 / +0,000 | 0,078 | reprovada |
| 4 | Nascimento ajustado | 7 | 1 / 6 | 14% | 78% | +5,0% / -17,5% | -0,0730 | 0,0270 | **-0,1000** | -0,100 / +0,000 | 0,100 | reprovada |
| 5 | Sniper paciente | 5 | 0 / 5 | 0% | 100% | +0,0% / -21,1% | -0,0867 | 0,0187 | **-0,1054** | -0,105 / +0,000 | 0,105 | reprovada |
| 6 | Hype original (referência) | 59 (+1 abertas) | 21 / 38 | 36% | 48% | +8,7% / -8,1% | +0,0013 | 0,1288 | **-0,1275** | -0,076 / -0,052 | 0,128 | reprovada |
| 7 | Nascimento evoluído (original, referência) | 4 | 0 / 4 | 0% | 100% | +0,0% / -39,3% | -0,1436 | 0,0136 | **-0,1572** | -0,157 / +0,000 | 0,157 | reprovada |
| 8 | Recuo rápido ajustado | 75 | 29 / 46 | 39% | 44% | +22,3% / -17,8% | +0,1345 | 0,3045 | **-0,1700** | -0,139 / -0,031 | 0,208 | reprovada |
| 9 | Hype recuo raso | 65 (+1 abertas) | 17 / 48 | 26% | 46% | +9,0% / -7,7% | -0,0782 | 0,1412 | **-0,2194** | -0,161 / -0,058 | 0,219 | reprovada |
| 10 | Recuo com stop móvel | 69 | 27 / 42 | 39% | 47% | +21,7% / -19,5% | +0,0448 | 0,2788 | **-0,2340** | -0,204 / -0,030 | 0,261 | reprovada |
| 11 | Hype com stop móvel | 59 (+1 abertas) | 17 / 42 | 29% | 57% | +6,1% / -8,1% | -0,1078 | 0,1279 | **-0,2357** | -0,142 / -0,094 | 0,236 | reprovada |
| 12 | Graduação | 27 | 2 / 25 | 7% | 34% | +38,4% / -19,9% | -0,3177 | 0,1033 | **-0,4211** | -0,258 / -0,163 | 0,445 | reprovada |
| 13 | Graduação com stop móvel | 78 | 25 / 53 | 32% | 59% | +10,2% / -14,7% | -0,2164 | 0,3106 | **-0,5269** | -0,233 / -0,294 | 0,531 | reprovada |
| 14 | Recuo longo com stop móvel | 50 | 8 / 42 | 16% | 31% | +47,1% / -21,5% | -0,3322 | 0,1958 | **-0,5280** | -0,361 / -0,167 | 0,528 | reprovada |
| 15 | Fluxo forte curto | 114 | 19 / 95 | 17% | 46% | +11,8% / -9,9% | -0,2577 | 0,4549 | **-0,7126** | -0,393 / -0,320 | 0,713 | reprovada |
| 16 | Momento com stop móvel largo | 205 | 86 / 119 | 42% | 52% | +19,5% / -21,2% | -0,0206 | 0,8257 | **-0,8463** | -0,206 / -0,640 | 1,205 | reprovada |
| 17 | Momento ajustado | 172 | 52 / 120 | 30% | 49% | +14,9% / -14,1% | -0,2347 | 0,6890 | **-0,9238** | -0,375 / -0,548 | 1,017 | reprovada |
| 18 | Momento com escada | 170 | 47 / 123 | 28% | 42% | +25,3% / -18,5% | -0,4082 | 0,6780 | **-1,0862** | -0,495 / -0,591 | 1,219 | reprovada |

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

