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
7. **Lançamento (03/12):** os 19 jogos saem juntos com a "Black Friday de Lançamento".
   - Durante 7 dias: -50% nos passes, 2x recompensas, código LAUNCH/LANCAMENTO e selo de Fundador.
   - O inglês é o idioma principal e o português vai como tradução.
   - O anúncio pago vai só para os 3 ou 4 melhores pela retenção.

---

## 5. Onde parou e o próximo passo

**Parou em (01/12/2026):** o Gibson mandou começar o grande projeto com os 7 campeões. Está escrito em `roblox/projeto/` (ler `projeto/README.md`): um motor em Luau e 4 jogos configurados (Crie um Bando Selvagem, Pescaria, +1 Aura de Herói, Meu Mercadinho). Sintaxe conferida; **nunca rodou no Studio**.

**Próximo passo, na ordem:**

1. O Gibson instala o Roblox Studio e segue a seção "Amanhã, com o Studio instalado" do `projeto/README.md`. Corrigir todo erro que ele mandar da janela Output.
2. Deixar o jogo 1 bonito: modelos de bicho, animação, som, mapa, tutorial, fala por IA.
3. Criar passes e produtos e preencher os ids.
4. Escrever os jogos que precisam de código próprio: boneco de pano com luta (sem sangue) e sobrevivência animal.
5. Publicar o jogo 1, divulgar com shorts, acompanhar em `controle_faturamento.csv`.
6. Antes de escolher o tema seguinte, rodar o radar de novo.

**Trabalho que dá para fazer SEM o Studio (fazer nesta ordem, em sessão nova, sem esperar o Gibson):**

1. FEITO em 01/12: tutorial (`client/Tutorial.client.luau`) e presente diário com sequência de 7 dias (`server/Diario.server.luau`). Missões do dia feitas (`server/Missoes.server.luau`, `client/Missoes.client.luau`).
2. FEITO em 01/12: fala por IA no motor (`TextGenerator:GenerateTextAsync`, resposta curta, sem texto do jogador, frase fixa de reserva). Som feito (`client/Som.client.luau`, sons padrão do Roblox). Luta: pisão especial e avanço no soco. Sobrevivência: o jogador vira bicho e muda de espécie com o nível (`server/Especie.server.luau`).
   **Resta sem o Studio:** mapas da luta, bando na sobrevivência. **Todo o resto depende de rodar no Studio.**
3. FEITO em 01/12: patas, rabo, focinho e pulinho. Falta som.
4. PRIMEIRA VERSÃO FEITA em 01/12 em `projeto/ragdoll/`: arena, soco que derruba como boneco de pano, 8 bonecos de treino, moedas, poder, placar, salvamento. Falta: mapas, poderes especiais, animação de soco, loja em Robux.
5. PRIMEIRA VERSÃO FEITA em 01/12 em `projeto/sobrevivencia/`: fome, sede, comida, lago, níveis com crescimento, predadores, dia e noite, salvamento. Falta: o jogador virar bicho de verdade (modelo e animação), espécies, bando, mapa bonito, loja.
6. FEITO em 01/12: `projeto/LOJA.md`.
7. FEITO em 01/12: `projeto/DIVULGACAO.md` (molde de ícone, miniaturas, título e 5 roteiros de shorts). As imagens só depois do jogo rodar.
8. Conferir sintaxe de tudo com `npx @johnnymorganz/stylua-bin --syntax Luau --check src`, commit e push a cada item.

**Ordem do Gibson (01/12):** ser criativo como produtor de jogos; cada jogo com elemento único e evolução sem limite. Plano em `projeto/DIFERENCIAIS.md` (seguir a seção "Ordem para construir"). Já feito: marco que dobra a renda a cada 25 unidades e números grandes.

**Exclusivos já escritos (01/12), em scripts separados que podem ser apagados sem quebrar o resto:** motor `server/Extras.server.luau` + `client/Extras.client.luau` (talento Instinto sem limite, +25% por nível; cruzamento que gera filhote único a cada 10 minutos); luta `server/Regras.server.luau` + `client/Regra.client.luau` (arena muda de regra a cada 3 minutos); sobrevivência `server/Bando.server.luau` (bando que cura, 4 estações). **Ainda sem código:** peixe do dia, fusão de heróis, rua viva, replay da queda, segunda camada de renascimento, papéis no bando, mapas extras da luta.

**Nomes definidos (01/12), em `projeto/NOMES.md`:** Raise an Alpha / Crie um Alfa; Catch the Kraken / Pesque o Kraken; +1 Aura Legends / +1 Aura Lendária; Street Food Empire / Rei do Bairro; Flop Fighters; Cub to King / De Filhote a Rei.

**Ordem do Gibson (01/12): copiar a estratégia dos 20 que mais faturam.** Medido e escrito em `projeto/ESTRATEGIA_TOP20.md`; seguir a seção "O que ainda falta copiar". Meta dele: 50 mil simultâneos nas primeiras semanas, depois 500 mil (o arquivo mostra os degraus reais).

**Ordem do Gibson (01/12): fechar nos nossos jogos as brechas dos 50 líderes.** Estudo e estado em `projeto/BRECHAS.md`; seguir a seção "O que falta". Feito no motor: códigos de resgate e VIP (`server/Codigos.server.luau`, `client/Codigos.client.luau`).

**Ordem do Gibson (01/12): mais 3 jogos.** Terror, um no caminho do Steal An Egg e um no caminho do Adopt Me. Desenho em `projeto/NOVOS3.md`. Terror já tem primeira versão em `projeto/terror/` (Noites das Lendas). **Próximo a escrever:** `projeto/resgate/` (Resgate Selvagem) e `projeto/lendas/` (Pequenas Lendas). São 10 pelos campeões, 9 projetos de jogo.

**Decisão do Gibson (01/12): no jogo 9 o ROUBO fica**, com flagrante e seguro para a vítima. Primeira versão em `projeto/roubo/`. Tabela de aprovação, falhas e proposta dos 10 jogos em `projeto/APROVACAO_E_FALHAS.md`; seguir "O que falta para fechar tudo". Único jogo sem código: o 10, Pequenas Lendas (`projeto/lendas/`).

**01/12: jogo 10 tem primeira versão** em `projeto/lendas/` (adotar, alimentar, brincar, crescer por cuidado, pet segue o dono; falta troca segura, casa, fala). Os 10 campeões têm código; nenhum rodou no Studio.
**Acesso ao computador do Gibson:** esta sessão é na nuvem e não enxerga o notebook. Para o Claude mexer nos arquivos de lá: ele abre o aplicativo Claude Desktop (ou `claude remote-control`) na pasta do repositório; aí usar `list_computer_folders` e `request_computer_folder`. Com `rojo serve` ligado, cada arquivo que o Claude edita entra no Studio sozinho. Clicar dentro do Studio (Play, publicar, criar passes) é com o Gibson.

**ORDEM DO GIBSON (01/12), vale para tudo:** não mandar lista de "ainda falta". Achou algo faltando ou errado: faz primeiro, confere, e só então relata o que estava faltando e como ficou. Só citar pendência se for impossível resolver daqui (o que depende do Studio ou de ação dele).
**Feito em 01/12 no jogo 10:** troca segura com dupla confirmação e aviso de troca desigual, casa por jogador com cor, fala do pet (`lendas/src/server/Social.server.luau`, `client/Social.client.luau`). **No motor:** destaque do dia que rende o triplo (peixe, herói ou prato do dia).

**Conta do Roblox do Gibson (01/12):** já existe, com telefone e e-mail verificados. Falta ele verificar a identidade (18+, com documento) e ligar a verificação em duas etapas. Não precisa comprar Robux agora; só a taxa de 1.000 Robux por jogo (R$ 59,00 no site) na hora de abrir cada jogo ao público mais novo.

**01/12: arquivos prontos para o Studio** em `projeto/abrir_no_studio/` (9 arquivos `.rbxlx`, um por jogo, gerados por `projeto/gerar_arquivos_studio.py`). O Gibson só precisa dar dois cliques e apertar Play. Sempre que mudar código, rodar o gerador de novo antes do commit.

**CAMINHO PARA O CLAUDE MEXER NO STUDIO (03/12):** o Roblox Studio tem servidor MCP embutido (create.roblox.com/docs/studio/mcp). No Studio: Assistant > "..." > Manage MCP Servers > ligar "Enable Studio as MCP server" > em Quick connect ligar Claude Desktop e Claude Code > reiniciar o Claude. Depois, numa sessão LOCAL do Claude Code no notebook (não na nuvem), aberta na pasta do repositório: "leia roblox/RETOMAR.md e continue". Essa sessão cria partes e scripts dentro do Studio, roda o teste e lê os erros sozinha. Primeiro jogo a montar: abrir `projeto/abrir_no_studio/01_Raise_an_Alpha.rbxlx` e testar.

**03/12: efeito de golpe em camadas no Flop Fighters** (`ragdoll/src/server/VFX.luau`: clarão, anel de onda de choque, faíscas, poeira, rastro no braço, tremida de câmera em `client/Tremer.client.luau`). Ideia tirada de reels de VFX que o Gibson mandou. O módulo serve para os outros jogos (pisão, poderes do +1 Aura, sustos do terror).

**Links de vídeo que o Gibson manda:** analisar quadro a quadro (Firecrawl influencers-club + HCTI com `<video>` e canvas), salvar a folha em `evidencias/`, registrar em `roblox/REELS_ANALISADOS.md` e aplicar no projeto o que for útil.

**03/12: loja de visual (UGC) nos 9 jogos** (`LojaAvatar.server.luau`/`.client.luau` em cada projeto): provar e comprar itens de avatar dentro do jogo; dono do jogo ganha 40% de qualquer item vendido nele. Falta a lista de IDs dos itens; ideias por jogo em `projeto/UGC.md`.

**03/12: loja no estilo dos líderes** (estudo em `projeto/LOJAS_DOS_LIDERES.md`, 3.861 itens dos 30 que mais faturam): oferta de entrada, turbo x2, boost do servidor, presente para amigo, pacotes e VIP no motor e em Flop Fighters, Roubo Selvagem e Pequenas Lendas. Cub to King e Noites das Lendas ainda sem moeda, então sem loja de Robux (só UGC).

**03/12: Claude + Blender + Studio.** Blender existe neste ambiente (`/usr/bin/blender`). Modelos da onda em `projeto/modelos3d/` (gerados por `fazer_modelos.py`). Poder ONDA (tecla Q, poder 5+) no Flop Fighters via `VFX.onda` em `ragdoll/src/server/VFX.luau`; usa MeshParts de ReplicatedStorage/VFXMeshes se importados.

**03/12: skills de jogo instaladas em `.claude/skills/`** (pacote aberto gamedev-skills, Apache 2.0; licença em `.claude/skills/_gamedev-skills-licenca/`). USAR SEMPRE ao mexer nos jogos: `router` escolhe; principais `roblox-luau`, `roblox-datastores`, `roblox-networking`, `roblox-ui`, `roblox-simulator-economy`, `roblox-studio-workflow`, `game-feel`. Já aplicado: salvamento seguro nos 9 jogos (UpdateAsync com tentativas e trava `SemSave_<script>` quando o carregamento falha). Próximas auditorias com as skills: `roblox-networking` (remotes), `roblox-simulator-economy` (curvas de preço), `game-feel`.

**03/12/2026, acabamento de cinema (reel 9):** `Cinema.server.luau` (luz, névoa, bloom, raios, cor, foco e nuvens, com clima por jogo) e `Construir.luau` (peças brilhantes voam e encaixam; a peça real não se move) entraram nos 6 projetos. Lote, bicho novo, casa e base nascem "se construindo". O gerador põe a luz Future no Lighting do .rbxlx. A névoa duplicada que existia em motor/terror foi tirada.

**03/12/2026, reel 10 (espada 3D):** `modelos3d/fazer_armas.py` gera Katana e Pedestal. No Flop Fighters, a katana fica no pedestal da arena; com poder 4 o jogador puxa e ganha o CORTE (tecla E, remote `Corte`, salvo em `dados.katana`). No motor, `Reliquia.server.luau` põe uma relíquia por jogo: depois do 1º renascimento, dá `MultReliquia` 1,5, salvo no DataStore `reliquia_v1_<Id>`.

**03/12/2026, reel 11 (roleta):** a roleta da sorte entrou nos 6 projetos.
- `Giro.server.luau`: DataStore `giro_v1`, remotes `Giro` e `EstadoGiro`, bindable `DarGiros`. O atributo `ProdutoGiros` é lido pelas lojas; em sobrevivência e terror, quem processa a compra é o próprio Giro (`CUIDA_DO_RECIBO`).
- `Giro.client.luau`: a fita de prêmios e a cena de cinema.
- Falta o ID do produto "3 giros" (`PRODUTO_GIROS = 0`).
- Vídeos de prévia: `projeto/previas/fazer_previa.py` (Blender). Gravação real só no Studio do Gibson.

**03/12/2026, reel 12 (mapas):** `Mundos.server.luau` no motor: 3 ilhas por jogo em x = 1500, 3000 e 4500, com portais em z = 30 perto do início. Destravam com 1, 3 e 6 renascimentos e dão o atributo `MultMundo` (+0,25 por mundo), multiplicado na renda. Os baús usam `DarMinutos`. Prévia em `previas/previa_mundos.mp4`.

**03/12 — Skill própria (reel 13, luisgroblox):** pasta `skill_roblox_jogos/` e `skill_roblox_jogos.zip` (3,2 MB), com 3 frentes: modelagem, interface e efeitos. Traz o código pronto, o Blender, os vídeos, os 9 `.rbxlx` e as skills de apoio. Foi entregue pelo chat. Por e-mail não deu: o envio pelo Gmail daqui exige o arquivo inteiro dentro da mensagem e não cabe. Para atualizar, refaça o zip com `zip -qr -9 skill_roblox_jogos.zip skill_roblox_jogos`.

**03/12 — Jogo 10, Estúdio Borrão (reel 14, TINTA):** é o terror P&B em `projeto/borrao/`, com o arquivo `abrir_no_studio/10_Estudio_Borrao.rbxlx`.
- Código: Mapa (36 salas geradas), Monstro (Borrão animado por Welds), servidor (rodadas, IA, caçada, armários, chaves, DataStore) e cliente (filme antigo, medo, susto). Conferido com stylua e com `luau-analyze`; ainda não rodou no Studio.
- Cabeça 3D: `modelos3d/fazer_borrao.py` gera `Borrao.fbx`. Para usar, importe em ReplicatedStorage/VFXMeshes com o nome Borrao.
- Prévia em vídeo: `previas/previa_terror.mp4`.
- Sons: preencher a tabela `SOM` no topo do Main com IDs da Creator Store.
- A skill foi refeita com terror, catálogo de todos os efeitos, os 10 jogos completos e as folhas dos reels. Remonte com `bash montar_skill.sh`.

**03/12 — Estudo do top 10 e mais 9 jogos (um por gênero):** os arquivos estão em `jogos_novos/`.
- `ESTUDO_TOP10_DEZ2026.md`: os 10 mais jogados em 01/12, o que eles têm em comum e quem faz o quê (Blender ou código).
- Cada jogo tem uma pasta com `<Nome>_DOCUMENTO.md` (história, enredo, cenário, laço, raridade, dinheiro e passo a passo com a skill) e `<Nome>.mp4` (prévia no Blender).
- Os jogos: Ninho das Nuvens, Esteira dos Esquisitos, Vila Maré, Mares de Âmbar, Quem Apagou a Luz?, Mina dos Bichinhos, Jardim em Guerra, Duelo Relâmpago, Ladeira Louca e Estúdio Borrão.
- Os 9 novos são **só documento e prévia**: o código Luau deles ainda não foi escrito. O Estúdio Borrão já tem código.
- Prévias:
  - cenas: `projeto/previas/previas_9_jogos.py -- <ninho|esteira|vila|mares|luz|mina|jardim|duelo|ladeira>`;
  - textos e vídeo: `montar_videos_jogos.py`.
- Zips por jogo: `bash montar_skill.sh && bash montar_zips_jogos.sh` gera `entregas/<Nome>.zip`. Cada zip tem menos de 30 MB e leva vídeo, documento, estudo, script do Blender e a skill universal. Os zips não vão para o git.
- **Próximo passo:** o Gibson escolhe qual dos 9 vira código primeiro. A sugestão é a Esteira dos Esquisitos, porque "roube um…" é o maior gasto do Brasil e já temos a base no jogo 8.

**03/12 — Lançamento dos 19 jogos com "Black Friday de Lançamento":** está tudo em `lancamento/`.
- Os 19 jogos: os 9 do projeto, o Borrão e os 9 novos. Supus que os "9 do computador da empresa" são os jogos 1 a 9; se forem outros, ponha nomes e imagens no `dados_lancamento.py`.
- `dados_lancamento.py`: nome, título (até 50 caracteres) e descrição (até 1000) em inglês e português, palavras-chave, gênero e palavra do ícone.
- `gerar_plano.py` gera:
  - `PLANO_LANCAMENTO_19_JOGOS.md`: promoção, passo a passo no Creator Hub, anúncios e calendário;
  - o `textos.md` de cada pasta.
- Capas:
  - `projeto/previas/capas_19.py -- <id>` faz a imagem crua no Blender (1920x1080);
  - `montar_capas.py` gera, em cada pasta, o ícone com e sem a faixa -50%, a capa com o selo Black Friday e a capa "NOVO!", em PT e EN.
- Regras da promoção:
  - preço "de" verdadeiro;
  - nada de sorte paga;
  - nada de recompensa por curtida.
- **Para outra sessão:** está tudo em `roblox/pacotes/`. Lá estão a conversa em texto, as 5 partes da skill, um zip por jogo e o guia `COMO_PUXAR_NA_OUTRA_SESSAO.md`.
- **Próximo passo:** o Gibson sobe os jogos seguindo o plano. Depois do dia 4, o anúncio vai só para os 3 ou 4 jogos com melhor retenção.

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
