# Teste de alta frequência — 08/12/2026, 14:03:22 a 15:03:22

Mesmo período, mesmas moedas, dois robôs demo (0,1 SOL por operação, todas as taxas):
- **Normal:** radar 4 s, analista 2 s, operador 1 s, até 3 posições por estilo, 5 min antes de voltar na mesma moeda.
- **Alta frequência:** radar 1 s, analista 1 s, operador 0,25 s, até 10 posições por estilo, 30 s antes de voltar na mesma moeda.

Chamadas às fontes de preço no teste rápido: 6339 (5 recusadas por excesso, 167 com erro).

| Estilo | Operações | Acerto | Ganho médio / perda média | Resultado | Custo pago em taxas |
|---|---|---|---|---|---|
| Recuo rápido — ALTA FREQ. | 10 | 50% | +20,8% / -25,5% | -0,0237 SOL (-1,2%) | ~0,040 SOL |
| Recuo rápido — normal | 4 | 25% | +29,6% / -7,5% | +0,0071 SOL (+0,4%) | ~0,016 SOL |
| Recuo longo — ALTA FREQ. | 11 | 36% | +34,7% / -25,9% | -0,0428 SOL (-2,1%) | ~0,044 SOL |
| Recuo longo — normal | 4 | 25% | +75,0% / -7,5% | +0,0525 SOL (+2,6%) | ~0,016 SOL |
| Nascimento — ALTA FREQ. | 15 | 33% | +17,7% / -9,8% | -0,0098 SOL (-0,5%) | ~0,060 SOL |
| Nascimento — normal | 27 | 44% | +15,3% / -9,6% | +0,0384 SOL (+1,9%) | ~0,108 SOL |
| Nascimento evoluído — ALTA FREQ. | 15 | 47% | +67,5% / -18,1% | +0,2893 SOL (+14,5%) | ~0,060 SOL |
| Nascimento evoluído — normal | 19 | 53% | +44,0% / -22,3% | +0,1853 SOL (+9,3%) | ~0,076 SOL |
| Hype (radar diário) — ALTA FREQ. | 6 | 17% | +7,7% / -7,8% | -0,0312 SOL (-1,6%) | ~0,024 SOL |
| Hype (radar diário) — normal | 2 | 0% | +0,0% / -7,5% | -0,0150 SOL (-0,8%) | ~0,008 SOL |
| Momento (comparação) — ALTA FREQ. | 26 | 31% | +15,1% / -13,8% | -0,1280 SOL (-6,4%) | ~0,104 SOL |
| Momento (comparação) — normal | 4 | 0% | +0,0% / -10,8% | -0,0432 SOL (-2,2%) | ~0,016 SOL |

**Total alta frequência:** 83 operações, +0,0538 SOL. **Total normal:** 60 operações, +0,2251 SOL.

