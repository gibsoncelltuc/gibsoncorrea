# RETOMAR: ponto exato de onde o trabalho do Roblox parou

Atualizado em 01/12/2026. **Qualquer sessão nova começa lendo este arquivo inteiro, antes de qualquer outra coisa.** Ao terminar cada etapa, atualizar a seção 4 e a seção 5, fazer commit e push.

Branch de trabalho: `claude/great-hamilton-oq9k0b`. Último commit do estudo: `c428fd0`.

---

## 1. Regras do Gibson (valem sempre)

- Responder em português, curto e honesto.
- **Não usar agentes, subagentes nem workflows.** Só a própria sessão faz o trabalho.
- Nunca informar problema sem já ter resolvido; não deixar nada pela metade; commit e push ao terminar.
- Foco maior no mercado **internacional**, mas sempre fazer os dois (mundo e Brasil).
- Não ficar preso a um tema; olhar lacuna (muita demanda, pouca oferta), idade de quem gasta, **volume total** (público × gasto) e o que sobra **no bolso em dólar e em real**.
- Meta declarada: top 20 do mundo. Ele mora no Brasil, tem notebook Windows, **ainda sem Roblox Studio instalado**.
- Não colocar nome, e-mail ou dados dele em requisições externas. Não abrir pull request sem ele pedir.

---

## 2. O que já está pronto (tudo commitado e enviado)

| Arquivo | Conteúdo |
|---|---|
| `roblox/CATALOGO_ROBLOX.md` | Análise do Reel, raio-X 2026, regras, 10 formas validadas, banco de criadores |
| `roblox/LACUNAS_ROBLOX.md` (versão 6) | Documento principal. Seções: 1 método, 2 idade, 3 dinheiro por país, 4 volume, 5 classificação mundo, 6 classificação Brasil, 7 recomendação, 8 bruto até o bolso, 9 três nichos de perto, 10 campeões, 11 top 20, 12 limites, 13 como repetir, 14 fontes |
| `roblox/PAGAMENTOS_ROBLOX.md` | Recebimento no Brasil: saque, rotas, conta internacional, cripto, Roblox Wallet, onde ver faturamento |
| `roblox/controle_faturamento.csv` | Planilha mensal de controle |
| `roblox/evidencias/` | Folhas de quadros dos reels analisados |
| `roblox/radar/` | Programas e dados (seção 3) |

---

## 3. Programas do radar (como repetir qualquer pesquisa)

```
cd roblox/radar
python3 radar.py coletar     # 18 mil jogos pela API pública (uns 25 minutos) -> dados/snapshot_*.json.gz
python3 radar.py analisar    # RELATORIO_RADAR.md
python3 dinheiro.py          # ranking oficial de faturamento (mundo, EUA, Brasil, celular, PC, console)
python3 volume.py            # RELATORIO_VOLUME.md
python3 bolso.py 5000        # bruto em dólar -> bolso em dólar e real (CPF e empresa)
python3 nichos.py coletar    # RELATORIO_3_NICHOS.md (passes, produtos, idade indicada)
python3 campeoes.py          # RELATORIO_CAMPEOES.md
python3 pagamentos.py        # RELATORIO_PAGAMENTOS.md
python3 benchmark_local.py   # referência de outros países
```

- Ambiente: os hosts `apis.roblox.com` e `games.roblox.com` já estão liberados. Instagram e outros sites só pelo Firecrawl. Para "ver" vídeo: HTML/CSS-to-Image com `<video>` e canvas.
- Estimativa de dinheiro: bruto por mês ≈ US$ 14 milhões ÷ posição no ranking (Brasil: US$ 794 mil ÷ posição). Erro de até 50%.
- Dólar usado: R$ 5,57 (30/11/2026). Atualizar `CAMBIO` em `bolso.py` ao refazer.
- Último snapshot: `dados/snapshot_20261201_0304.json.gz`.

---

## 4. Decisões já tomadas (não refazer)

1. **Primeiro projeto (internacional):** jogo "Crie um…" com personagem que responde por IA, tema de **bicho selvagem** (matilha, dinossauro ou colônia), em inglês e português. Resposta curta por rodada, sem conversa livre com memória (senão vira 18+). Sem sorteio pago.
2. **Segundo projeto:** outro formato de massa no mesmo motor, escolhido pelo radar na semana (pescar, "jogue X para…" ou boneco de pano com luta, sem sangue).
3. **Frente Brasil:** o jogo mundial já sai em português; jogo só brasileiro = magnata de comércio do dia a dia, depois incremental de anime em português.
4. Defesa de torre, sobrevivência animal completa e RPG por turnos ficam para depois.
5. **Recebimento:** começar pela transferência local em reais (Tipalti). No CPF para jogo mundial; empresa no Simples só compensa para jogo de público brasileiro acima de uns US$ 1.500 por mês. Cripto só depois de receber.
6. Regra de bolso: sobra cerca de 70% do bruto (80% abaixo de US$ 1.000 por mês).

---

## 5. Onde parou e o próximo passo

**Parou em:** estudo completo entregue (campeões e recebimento). Nenhuma tarefa pela metade. Aguardando o Gibson dizer "pode começar" para o jogo.

**Próximo passo, na ordem:**

1. Perguntar uma vez se pode começar o desenho do "Crie um…" de bicho selvagem. Se ele já tiver dito sim, não perguntar.
2. Rodar `radar.py coletar`, `dinheiro.py`, `volume.py` e `campeoes.py` para conferir se o formato continua subindo (os dados são de 01/12/2026).
3. Escrever `roblox/jogo1/DESENHO.md`: ciclo do jogo, o que vende (passes e produtos com preço, sem sorteio), onde entra a IA, lista de bichos, textos em inglês e português.
4. Escrever o código em `roblox/jogo1/` no formato Rojo (Luau), pronto para abrir no Studio.
5. Passos que só o Gibson faz: instalar Roblox Studio no Windows, verificar a conta 18+ com documento, ligar verificação em duas etapas, criar o jogo vazio (o primeiro precisa do Studio), preencher W-8BEN em Finances > Taxes antes do primeiro saque.
6. Depois de publicado: divulgar com shorts, acompanhar na planilha `controle_faturamento.csv`.

**Pendências sem resposta (só confirmam na prática):** taxa fixa de cada forma de saque; se o portal aceita conta em dólar nos EUA para quem mora no Brasil; data do Roblox Wallet no Brasil; enquadramento fiscal final (contador).

---

## 6. Histórico curto dos pedidos

1. Mapear o ecossistema, analisar o Reel quadro a quadro, 10 formas validadas, lacunas, projeto.
2. Foco internacional, pesquisar mais criadores.
3. Outros temas além de terror.
4. Garimpar e classificar lacunas nos dois mercados.
5. Idade de quem gasta e volume financeiro por nicho.
6. Considerar volume total, não só gasto por pessoa.
7. Quanto sobra no bolso em dólar e real.
8. Estudo de perto de três nichos.
9. Campeões de cada mercado e como receber no Brasil (real, conta internacional, cripto).
10. Mecanismo para retomar de onde parou (este arquivo).
