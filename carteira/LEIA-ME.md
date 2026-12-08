# Vortyx — pague, receba e guarde em dólar digital (Gibson e esposa)

App web instalável (PWA) para celular e computador. Sem servidor: as chaves ficam só no aparelho.

## Abrir e instalar
- Link: https://gibsoncelltuc.github.io/gibsoncorrea/
- Android (Chrome): ⋮ → Instalar app. iPhone (Safari): Compartilhar → Adicionar à Tela de Início.
- Computador (Chrome/Edge): ícone de instalar na barra de endereço.

## O que tem
- Carteira própria: Bitcoin, Ethereum, BNB Chain, Polygon, Base, Solana (USDT/USDC e qualquer token/memecoin da Solana).
- 12 palavras (padrão BIP39, compatível com MetaMask/Phantom/Trust).
- Cofre AES-256-GCM, senha com scrypt, entrada por rosto/digital (passkey PRF), código de 6 dígitos (TOTP), trava automática.
- Plano B: kit de recuperação trancado com uma "frase da memória" (pode ditar por voz). Precisa do kit + frase.
- Mercado em reais, gráfico de velas, termômetro (RSI/médias), memecoins com selo de risco, alertas de preço.
- Troca na Solana (Jupiter) e ordem limite que executa com o app fechado.
- Notícias (Livecoins, Portal do Bitcoin, Cointelegraph BR).
- **Pagar Pix** (botão central): lê o QR do mercado/posto/farmácia pela câmera ou "copia e cola", confere se o QR foi adulterado (CRC), mostra loja, cidade, categoria e quanto sai em USDT/USDC. Quem liquida o Pix é o parceiro autorizado escolhido em Mais → Parceiro do Pix (Bitget Wallet, Oobit, Binance ou RedotPay); o Vortyx copia o código, abre o parceiro e anota o gasto.
- **Receber com Pix**: gera QR Code Pix (com ou sem valor) na chave Pix da sua conta no parceiro; ou QR cripto (USDT/USDC).
- **Dolarizar**: troca direta para USDC na Solana; saldo em R$ ou US$ com "% dolarizado".
- **Finanças**: gastos do mês por categoria, meta, extrato (planilha CSV), assistente de economia (roda no aparelho) e postos perto de você (OpenStreetMap) com o preço por litro que você pagou.
- **Arbitragem** (Mercado → Arbitragem):
  - *Robô na Solana (opera sozinho)*: procura diferença de preço entre 7 corretoras descentralizadas para 10 moedas e, se ligado, compra e vende **na mesma transação** com mínimo garantido — se não der lucro, a rede cancela tudo. Simula antes de enviar, limite de 20 por hora, pausa após 3 recusas, diário com link de cada operação.
  - *Entre corretoras (radar)*: Binance, Foxbit, Mercado Bitcoin, OKX e Jupiter ao vivo, lucro depois de todas as taxas, robô vigia com alarme e alerta de golpe.
- Guia de cartão cripto.

## Desenvolver
```
cd carteira && npm install
npm run dev        # testar
npm test           # testes do núcleo (chaves, cofre, kit, 2FA)
NODE_USE_ENV_PROXY=1 npx tsx testes/simular.test.ts   # simulações na rede real (sem gastar)
NODE_USE_ENV_PROXY=1 npx tsx testes/arbsol-simular.mts # robô de arbitragem: transação única + proteção, simulado na rede
NODE_USE_ENV_PROXY=1 npx tsx testes/arb-ao-vivo.mts    # radar entre corretoras com preços reais
npm run build      # gera ../docs (o que o GitHub Pages publica)
```
