# Grande projeto: 7 campeões, um motor

Atualizado em 01/12/2026. Código em `projeto/motor/` (Luau, formato Rojo). **Ainda não foi rodado no Roblox Studio**: a sintaxe foi conferida aqui, o comportamento só se confirma no Studio.

## Os jogos

| # | Campeão | Jogo | Estado |
|---|---|---|---|
| 1 | Mundo: "crie um…" | Raise an Alpha / Crie um Alfa | Código pronto no motor (`CrieUmBicho`) |
| 2 | Mundo: sobrevivência animal | Cub to King / De Filhote a Rei, em `projeto/sobrevivencia/` | Primeira versão escrita |
| 3 | Mundo: boneco de pano com luta | Flop Fighters, em `projeto/ragdoll/` | Primeira versão escrita |
| 4 | Mundo: pescar | Catch the Kraken / Pesque o Kraken | Código pronto no motor (`Pescaria`) |
| 5 | Brasil: incremental | +1 Aura Legends / +1 Aura Lendária | Código pronto no motor (`MaisUmAnime`) |
| 6 | Brasil: anime | Mesmo jogo do 5, com heróis originais (sem marca de terceiros) | Junto com o 5 |
| 7 | Brasil: magnata | Street Food Empire / Rei do Bairro | Código pronto no motor (`Mercadinho`) |

## O que o motor já faz

- Lote próprio para cada jogador (até 12 por servidor), criado por código.
- Comprar itens com preço que sobe, renda por segundo, ação que dobra a renda por 45 segundos, renascer com bônus.
- Bichos aparecem no lote; o bicho fala uma frase curta ao ser alimentado.
- Salvamento, renda fora do jogo (até 4 horas, a 25%), placar de renascimentos.
- Interface em inglês e português, escolhida pelo idioma da conta, feita para celular e computador.
- Tutorial, presente diário com sequência de 7 dias e missões do dia.
- Venda em Robux preparada (2 passes e 3 pacotes de moedas), **sem sorteio pago**. Os ids ficam em 0 até criar os itens.
- Proteção contra spam de pedidos; toda regra de dinheiro roda no servidor.

## O que falta para ficar com cara de jogo grande

1. Rodar no Studio e corrigir o que aparecer.
2. Modelos de bicho de verdade (hoje são bolas com cabeça, olhos e orelhas), animação e som.
3. Mapa com cenário, ícone e miniaturas.
4. Conferir no Studio a fala do bicho por IA (já escrita; se a função não estiver liberada na conta, ele usa as frases fixas).
5. Tutorial dos primeiros 60 segundos, missões diárias, eventos.
6. Criar os passes e produtos e pôr os ids em `src/shared/jogos/<jogo>.luau`.
7. Jogos 2 e 3, com código próprio.

## Jeito mais fácil: abrir o arquivo pronto

Em `projeto/abrir_no_studio/` há um arquivo `.rbxlx` por jogo, já com todo o código dentro. Não precisa de Rojo nem de copiar script.

1. Instalar o Roblox Studio e entrar na conta.
2. Dar dois cliques no arquivo do jogo (comece pelo `01_Raise_an_Alpha.rbxlx`).
3. Apertar Play. Mandar para o Claude o que aparecer em vermelho na janela Output.
4. Para o salvamento funcionar: File > Publish to Roblox As (cria o jogo na conta, privado) e depois Game Settings > Security > "Enable Studio Access to API Services".

Quando o código mudar, rodar `python3 gerar_arquivos_studio.py` gera os arquivos de novo.

## Jeito com Rojo (para o Claude editar ao vivo)

1. Instalar o Roblox Studio e entrar com a conta.
2. Criar um jogo novo (modelo Baseplate) e apagar a Baseplate e o SpawnLocation que vêm nele.
3. Trazer o código: instalar o Rojo (plugin do Studio + programa), rodar `rojo serve` na pasta `roblox/projeto/motor` e clicar em Connect no plugin. Sem Rojo: copiar cada arquivo de `src/` para um script de mesmo tipo no lugar indicado em `default.project.json`.
4. Em Game Settings > Security, ligar "Enable Studio Access to API Services" (para o salvamento).
5. Apertar Play. Mandar para o Claude qualquer erro vermelho da janela Output.
6. Para trocar de jogo: mudar a linha `JOGO` em `src/shared/Config.luau`.
