# Relatório do bot do Vortyx — 07/12/2026, 23:31:05

Método: cada configuração foi treinada nos primeiros 70% do histórico e depois testada nos 30% finais, que ela nunca viu (fora da amostra). Taxas e derrapagem nos dois lados, entrada só no candle seguinte ao sinal, stop conta primeiro quando stop e alvo caem no mesmo candle. "Quebrou" = perdeu metade da conta.

## Criptomoedas (Binance, 5 min)
Ativos: BTC, ETH, SOL, BNB, XRP, DOGE · 62 dias de histórico · 13392 configurações testadas.

- No treino, **1776** configurações quebraram pelo menos uma conta (13,3%) e **334** ficaram no positivo na mediana (2,5%).
- Campeã: **1h · RSI3<15 · stop 3ATR · alvo livre · máx 12 velas · compra e venda**
  - treino (70%): mediana +4,6%
  - **fora da amostra (30% final): média -0,6%**, pior queda -4,0%, 66 operações, acerto 36%, contas quebradas 0/6
  - comparação: só comprar e segurar no mesmo período deu média -21,5%
  - por ativo (fora da amostra): BTC -0,3% · ETH +0,4% · SOL -1,5% · BNB -2,8% · XRP -2,0% · DOGE +2,5%
- Contas demo (dividida igualmente entre os ativos): US$ 1.000 → US$ 994 · US$ 5.000 → US$ 4.970 · US$ 10.000 → US$ 9.940
- Outras finalistas fora da amostra: 1h -2,6% · 1h -2,4% · 1h -3,2% · 1h -2,3% · 1h -5,5% · 1h -2,3% · 1h -0,7%

## Memecoins Solana (pools reais, 5 min)
Ativos: BONK, TRUMP, PENGU, MEW, GOAT, MOODENG, BOME, USELESS, CLAUDIA*, Pois*, mihao*, QI*, AVA* · 56 dias de histórico · 6696 configurações testadas.

- No treino, **1330** configurações quebraram pelo menos uma conta (19,9%) e **0** ficaram no positivo na mediana (0,0%).
- Campeã: **15min · Explosão 2% vol×3 · stop 3ATR · alvo 1.5ATR · máx 48 velas · só compra**
  - treino (70%): mediana -0,2%
  - **fora da amostra (30% final): média +1,3%**, pior queda -5,3%, 115 operações, acerto 66%, contas quebradas 0/13
  - comparação: só comprar e segurar no mesmo período deu média +26,5%
  - por ativo (fora da amostra): BONK +0,3% · TRUMP -0,8% · PENGU +0,2% · MEW +0,0% · GOAT -1,4% · MOODENG +0,3% · BOME -1,3% · USELESS -0,7% · CLAUDIA* +17,2% · Pois* +4,9% · mihao* -3,5% · QI* -2,6% · AVA* +4,1%
- Contas demo (dividida igualmente entre os ativos): US$ 1.000 → US$ 1.013 · US$ 5.000 → US$ 5.065 · US$ 10.000 → US$ 10.129
- Outras finalistas fora da amostra: 1h -0,5% · 1h +0,4% · 1h -0,6% · 1h -0,4% · 1h -0,7% · 1h -0,3% · 1h +0,5%

## Forex (5 min)
Ativos: EURUSD, GBPUSD, USDJPY, BRL, AUDUSD · 83 dias de histórico · 9504 configurações testadas.

- No treino, **0** configurações quebraram pelo menos uma conta (0,0%) e **222** ficaram no positivo na mediana (2,3%).
- Campeã: **1h · Rompe12 · stop 3ATR · alvo 3ATR · máx 12 velas · compra e venda**
  - treino (70%): mediana +1,1%
  - **fora da amostra (30% final): média +2,8%**, pior queda -3,7%, 234 operações, acerto 60%, contas quebradas 0/5
  - comparação: só comprar e segurar no mesmo período deu média -1,3%
  - por ativo (fora da amostra): EURUSD +1,6% · GBPUSD +1,8% · USDJPY -0,9% · BRL +6,1% · AUDUSD +5,2%
- Contas demo (dividida igualmente entre os ativos): US$ 1.000 → US$ 1.028 · US$ 5.000 → US$ 5.138 · US$ 10.000 → US$ 10.277
- Outras finalistas fora da amostra: 1h +0,7% · 1h +0,9% · 1h +0,8% · 1h +0,9% · 1h +1,8% · 1h +0,9% · 1h +0,6%

## Ações EUA e B3 (5 min)
Ativos: AAPL, NVDA, TSLA, MSFT, PETR4.SA, VALE3.SA, ITUB4.SA · 84 dias de histórico · 9504 configurações testadas.

- No treino, **15** configurações quebraram pelo menos uma conta (0,2%) e **479** ficaram no positivo na mediana (5,0%).
- Campeã: **15min · RSI7<35 · stop 3ATR · alvo 6ATR · máx 48 velas · compra e venda**
  - treino (70%): mediana +4,1%
  - **fora da amostra (30% final): média +0,3%**, pior queda -7,0%, 70 operações, acerto 37%, contas quebradas 0/7
  - comparação: só comprar e segurar no mesmo período deu média -8,2%
  - por ativo (fora da amostra): AAPL -2,1% · NVDA +11,4% · TSLA -5,8% · MSFT +0,4% · PETR4.SA +5,1% · VALE3.SA -4,6% · ITUB4.SA -2,3%
- Contas demo (dividida igualmente entre os ativos): US$ 1.000 → US$ 1.003 · US$ 5.000 → US$ 5.014 · US$ 10.000 → US$ 10.028
- Outras finalistas fora da amostra: 15min -1,1% · 15min -0,9% · 15min -0,6% · 15min -1,3% · 1h +1,4% · 15min +0,1% · 15min +0,2%

---
Tempo de processamento: 17 s. Resultado passado não garante resultado futuro; 30% fora da amostra é um teste honesto, não uma promessa.
