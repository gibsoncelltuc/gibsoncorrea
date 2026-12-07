# Cofre — carteira cripto pessoal (Gibson e esposa)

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
- Pix ↔ cripto pelo caminho legal (corretora autorizada) e guia de cartão cripto.

## Desenvolver
```
cd carteira && npm install
npm run dev        # testar
npm test           # testes do núcleo (chaves, cofre, kit, 2FA)
NODE_USE_ENV_PROXY=1 npx tsx testes/simular.test.ts   # simulações na rede real (sem gastar)
npm run build      # gera ../docs (o que o GitHub Pages publica)
```
