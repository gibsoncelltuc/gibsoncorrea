# Teste de alta frequência — 08/12/2026, 15:06:28 a 17:55:28

Mesmo período, mesmas moedas, dois robôs demo (0,1 SOL por operação, todas as taxas):
- **Normal:** radar 4 s, analista 2 s, operador 1 s, até 3 posições por estilo, 5 min antes de voltar na mesma moeda.
- **Alta frequência:** radar 1 s, analista 1 s, operador 0,25 s, até 10 posições por estilo, 30 s antes de voltar na mesma moeda.

Chamadas às fontes de preço no teste rápido: 17221 (22 recusadas por excesso, 1373 com erro).

| Estilo | Operações | Acerto | Ganho médio / perda média | Resultado | Custo pago em taxas |
|---|---|---|---|---|---|
| Recuo rápido — ALTA FREQ. | 12 | 25% | +25,4% / -21,8% | -0,1205 SOL (-6,0%) | ~0,048 SOL |
| Recuo rápido — normal | 3 | 0% | +0,0% / -20,5% | -0,0615 SOL (-3,1%) | ~0,012 SOL |
| Recuo longo — ALTA FREQ. | 10 | 20% | +46,5% / -25,9% | -0,1145 SOL (-5,7%) | ~0,040 SOL |
| Recuo longo — normal | 3 | 0% | +0,0% / -20,5% | -0,0615 SOL (-3,1%) | ~0,012 SOL |
| Nascimento — ALTA FREQ. | 34 | 32% | +10,4% / -15,5% | -0,2421 SOL (-12,1%) | ~0,136 SOL |
| Nascimento — normal | 30 | 27% | +17,4% / -12,9% | -0,1442 SOL (-7,2%) | ~0,120 SOL |
| Nascimento evoluído — ALTA FREQ. | 24 | 38% | +15,7% / -18,3% | -0,1299 SOL (-6,5%) | ~0,096 SOL |
| Nascimento evoluído — normal | 25 | 28% | +14,5% / -21,1% | -0,2583 SOL (-12,9%) | ~0,100 SOL |
| Hype (radar diário) — ALTA FREQ. | 13 | 62% | +7,2% / -7,9% | +0,0181 SOL (+0,9%) | ~0,052 SOL |
| Hype (radar diário) — normal | 12 | 50% | +10,1% / -5,9% | +0,0251 SOL (+1,3%) | ~0,048 SOL |
| Momento (comparação) — ALTA FREQ. | 30 | 30% | +17,5% / -13,1% | -0,1187 SOL (-5,9%) | ~0,120 SOL |
| Momento (comparação) — normal | 16 | 44% | +16,1% / -10,8% | +0,0153 SOL (+0,8%) | ~0,064 SOL |

**Total alta frequência:** 123 operações, -0,7074 SOL. **Total normal:** 89 operações, -0,4852 SOL.

