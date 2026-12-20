# Estudo do projeto "LotPath AI" (micro-SaaS de rastreabilidade de lotes)

Data: 20/12/2026. Fontes conferidas na web hoje: site lotpath.com, Federal Register (FDA) e ANVISA.

## 1. Veredito em uma frase
A ideia é boa (dor real, cobrança mensal, pouca concorrência feita para o pequeno produtor brasileiro), mas o documento tem **erros graves** que precisam ser corrigidos antes de gastar um real ou uma hora de código: o nome já tem dono, metade dos números não sustenta o argumento e o plano foi escrito para os EUA, não para o Brasil.

## 2. Erros encontrados no documento (e a correção)

| # | O que o documento diz | O problema | Correção |
|---|---|---|---|
| 1 | Nome "LotPath AI" | **Já existe a Lotpath (lotpath.com)**, software de rastreabilidade e qualidade de alimentos. O próprio documento a lista como concorrente. Usar o nome = risco de marca e confusão. | Trocar o nome. Sugestões: **Rastro Lote**, **LoteSeguro**, **Rota do Lote** (checar INPI e domínio .com.br antes). |
| 2 | "FSMA 204 é janela 2025-2026" | O FDA **adiou o FSMA 204 de 20/01/2026 para 20/07/2028**. E é regra dos EUA: só vale para quem exporta alimento para lá. | No Brasil a base legal é a **RDC ANVISA 655/2022** (recolhimento de alimentos): a empresa precisa ter registro da **origem do que recebe e do destino do que entrega**. É exatamente o que o produto faz. Esse é o argumento de venda. |
| 3 | CSRD como pressão | A CSRD é europeia e o pacote "Omnibus" de 2025 tirou as pequenas empresas do alcance. Não se aplica a PME brasileira. | Retirar. |
| 4 | "Multas ambientais de R$ 5,29 milhões" | Multa ambiental de operação industrial grande. Não tem relação com rastreabilidade de lote em fábrica de molho com 10 funcionários. Gancho exagerado afasta o cliente certo e pode soar como promessa de medo. | Usar a dor real: **recolher tudo** em vez de só o lote afetado, perder o contrato com a rede de supermercado, autuação da vigilância sanitária. |
| 5 | Gráfico 2: PMEs 18% x grandes 15% | O próprio dado mostra que **não há lacuna** de adoção. O gráfico contradiz o argumento. | Retirar o gráfico. |
| 6 | Preços em dólar (US$ 79/149/299) | PME brasileira não paga US$ 149 (~R$ 800+) por um módulo. | Preço em real: **R$ 97 / R$ 197 / R$ 397** por mês, com teste de 14 dias. |
| 7 | "Depoimento fictício" no calendário (semanas 5-6) | Depoimento inventado é propaganda enganosa (CDC) e quebra a nossa regra. | Só depoimento real, com autorização. Antes disso, usar demonstração com dados de exemplo **marcados como exemplo**. |
| 8 | Stack: "Cursor + Claude 3.5 Sonnet", US$ 200/mês | Modelo desatualizado, e o Cursor de US$ 200 é dispensável: eu (Claude Code) escrevo o código aqui. Supabase grátis pausa o projeto parado: não serve para cliente pagante. | Custo real inicial: Supabase Pro (US$ 25) + Vercel (grátis no início, US$ 20 depois) + domínio. **~R$ 150-300/mês**. |
| 9 | "CAC US$ 0, payback imediato" | Orgânico não é custo zero: é o seu tempo, por 12-18 meses. Venda para fábrica exige conversa, demonstração e ajuda na implantação. | Contar o tempo. Os 10 primeiros clientes vêm de conversa direta, não de vídeo. |
| 10 | "IA para extrair dados de PDF de nota fiscal" | No Brasil não precisa de IA: a **NF-e em XML** já traz produto, quantidade, cliente e, no grupo `rastro`, número do lote, fabricação e validade. | **Importar o XML da NF-e** (entrada do fornecedor e saída para o cliente) monta a árvore de rastreio sozinha. É o maior diferencial possível no Brasil, e nenhum concorrente estrangeiro tem. |

## 3. O que está certo e vale manter
- **Foco em uma tarefa só:** "dado um lote suspeito, mostre os insumos, os produtos e os clientes afetados". MVP pequeno, fácil de explicar.
- **Não ser ERP:** não controlar estoque nem financeiro na primeira versão.
- **Botão "Simular recolhimento" na tela inicial** e lembrete de simulação mensal (combate o cancelamento por falta de uso).
- **Iscas gratuitas:** checklist de inspeção da vigilância sanitária, calculadora de custo de recolhimento e planilha de registro de lote.
- **Público:** molhos, conservas, doces, cachaças e cervejas artesanais, panificação, cosméticos e saneantes artesanais. Todos produzem em lote e vendem para mercado ou distribuidor.

## 4. Projeção corrigida (honesta)
O documento projeta 90-120 clientes em 24 meses só com orgânico. Para uma pessoa sozinha, sem CNPJ e sem experiência de venda B2B, isso é otimista.

| Prazo | Cenário realista | Receita/mês (R$ 197 médio) |
|---|---|---|
| 3 meses | validação: 20 conversas, 3-5 pré-vendas | R$ 0-1.000 |
| 6 meses | 5-15 clientes | R$ 1.000-3.000 |
| 12 meses | 20-40 clientes | R$ 4.000-8.000 |

Sem promessa: depende de você conversar com produtores de verdade.

## 5. Bloqueios reais (só você resolve)
1. **CNPJ:** cliente empresa pede nota fiscal de serviço. Sem CNPJ (MEI não cobre software sob encomenda em todos os casos; consultar contador) não dá para faturar para fábrica. Decisão sua.
2. **Contas:** Supabase, Vercel, domínio e meio de pagamento recorrente (Kiwify faz assinatura e já está conectada; Stripe exige CNPJ ou conta verificada).
3. **LGPD:** o sistema guarda dados de clientes das fábricas. Precisa termo de uso e política de privacidade (eu escrevo; você publica).
4. **Tempo de atendimento:** fábrica liga quando dá problema. Alguém precisa responder.

## 6. Plano recomendado (ordem certa: validar antes de construir)
**Fase 1, validação (2-4 semanas, custo ~zero):**
1. Escolher o novo nome e checar o INPI e o domínio.
2. Eu faço a landing page com a isca "Checklist: sua fábrica passa num recolhimento da ANVISA?" e a captura de e-mail.
3. Você conversa com 20 pequenos produtores (feiras, Instagram, associações e cooperativas). Eu preparo o roteiro de perguntas.
4. Meta: 3 pré-vendas (primeiro mês pago adiantado ou carta de intenção). Sem isso, não construir.

**Fase 2, MVP (2-3 semanas, depois da validação):** eu escrevo o código (Next.js + Supabase): cadastro de fornecedores e insumos, lote de produção, QR Code, árvore de recolhimento, PDF do relatório, alerta de lote incompleto e **importação de XML da NF-e**.

**Fase 3, conteúdo:** os 10 roteiros de vídeo do documento, refeitos para o Brasil (ANVISA, vigilância sanitária, supermercado) e sem depoimento inventado.

## 7. Encaixe com a Olvayo
É um negócio diferente de tudo o que temos (livros, kits, afiliados): **venda para empresa**, com suporte e contrato. Pode ser um bom negócio de receita recorrente, mas exige o seu tempo de venda. Sugestão: fazer só a Fase 1 agora (barata) e decidir com dados.
