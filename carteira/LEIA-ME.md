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
- **IA Vyx** (Início → IA Vyx): vasculha 5 fontes ao vivo (DexScreener, GeckoTerminal, Jupiter) atrás das melhores memecoins da Solana, dá nota de 0 a 100 em 6 critérios (tendência, pressão de compra, volume, liquidez, idade, segurança do contrato pela RugCheck), sinal ENTRAR/OBSERVAR/EVITAR, plano com entrada, stop e alvos, caçada automática com aviso, conversa e placar de acertos. Roda no aparelho (não é ChatGPT); não adivinha o futuro.
- **Meu token**: cria a sua moeda na Solana (Token-2022, nome/símbolo/logo gravados nela, sem poder de congelar, taxa automática opcional, quantidade travada); treino grátis na rede de teste; distribuir para várias carteiras, coletar taxas, queimar, criar mais, travar.
- **Jogo Caça-Moedas**: jogo original com o símbolo da sua moeda, placar e prêmio pago na moeda.
- **Navegador e privacidade**: redes sociais e Web3 com detector de golpe em todo link, raio-X (IP, país, vazamento WebRTC, fuso) para conferir a VPN, e guias de VPN (Mullvad/Proton), DNS privado e Tor/Orbot. Um app web não consegue ser VPN nem Tor.
- **Vyx Scalp** (Início → Scalp): três braços trabalhando juntos. *Radar*: cada moeda nova da pump.fun no segundo em que nasce (PumpPortal) e todos os negócios da pump.fun ao vivo direto da rede Solana (grátis, ~50–90 por segundo), mais DexScreener e GeckoTerminal. *Analista*: nota de 0 a 100 checando X (perfil próprio ou post emprestado, X repetido em outras moedas), Telegram (membros, no servidor), site, descrição, nome copiado/enxame de cópias, histórico do criador (quantas moedas lançou e quantas morreram, pela RugCheck), quanto o criador comprou e se vendeu, concentração das 10 maiores carteiras, robôs no 1º segundo e contrato. *Operador*: scalp rápido com 3 estilos em conta demo ao mesmo tempo (placar mostra qual ganha), entrada e saída no preço real da curva com todas as taxas; modo real opcional pela PumpPortal com limite de perda diária. Para 24 h: `servidor/scalp24h.mts`.
- **Assistente de investimento** (Início → Assistente): fala e ouve em português (botão de microfone e conversa contínua de mãos livres). Modo local grátis: preços ao vivo, melhores memecoins agora, análise de uma moeda, situação do robô, resultado dos testes e explicações (scalp, stop, DeFi, imposto, cartão…). Modo Claude opcional com a chave da Anthropic do próprio usuário (guardada só no aparelho): conversa livre usando os dados ao vivo do app como ferramentas.
- **Robô em conta demo** (Início → Robô): contas de US$ 1 mil, 5 mil e 10 mil para memecoins, cripto, forex e ações tokenizadas; dinheiro de mentira, preço de verdade. Cada mercado usa a configuração campeã dos testes (`RELATORIO_BOT.md`); se a conta cair 50% troca sozinho para a próxima e anota.
- **Lançar token**: simulador da curva da pump.fun (500 lançamentos), lançamento real no pump.fun ou bonk.fun pelo PumpPortal (metadados pelo Pinata ou link próprio), e guia honesto de captação para o game (CVM, crowdfunding, custo de rede própria, servidor grátis).
- **Comunidade**: divulgar em X, Telegram, WhatsApp, Facebook e Reddit e mural descentralizado (Nostr) assinado com a sua chave.
- **Cartão**: comparação (Bitget Wallet Card recomendado, RedotPay, Bybit/Binance) e recarga em USDT.

## Desenvolver
```
cd carteira && npm install
npm run dev        # testar
npm test           # testes do núcleo (chaves, cofre, kit, 2FA)
NODE_USE_ENV_PROXY=1 npx tsx testes/simular.test.ts   # simulações na rede real (sem gastar)
NODE_USE_ENV_PROXY=1 npx tsx testes/arbsol-simular.mts # robô de arbitragem: transação única + proteção, simulado na rede
NODE_USE_ENV_PROXY=1 npx tsx testes/arb-ao-vivo.mts    # radar entre corretoras com preços reais
NODE_USE_ENV_PROXY=1 npx tsx testes/vyx-ao-vivo.mts    # IA Vyx com dados reais
NODE_USE_ENV_PROXY=1 npx tsx testes/otimizar.mts      # testa milhares de configurações por mercado e grava src/core/presets.json + RELATORIO_BOT.md
NODE_USE_ENV_PROXY=1 HORAS=10 npx tsx testes/noite.mts # robô a noite toda em contas demo ao vivo → RELATORIO_NOITE.md
NODE_USE_ENV_PROXY=1 npx tsx servidor/scalp24h.mts     # Vyx Scalp 24 h (demo; REAL=1 CHAVE=... para valer)
NODE_USE_ENV_PROXY=1 HORAS=1.5 npx tsx servidor/gravar.mts  # grava todos os negócios da pump.fun
PASTA=./gravacao npx tsx testes/scalp-backtest.mts     # testa regras de scalp nos negócios gravados
NODE_USE_ENV_PROXY=1 npx tsx testes/assistente.mts   # assistente no modo local
NODE_USE_ENV_PROXY=1 npx tsx testes/lancamento.mts   # curva da pump.fun + transação real de lançamento simulada
npx tsx testes/token-devnet.mts                       # criar token de verdade numa Solana local (LiteSVM)
npm run build      # gera ../docs (o que o GitHub Pages publica)
```
