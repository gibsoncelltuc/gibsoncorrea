# Ninho das Nuvens

**Gênero:** pets e família (roleplay com pets).
**Formato que inspira:** Adopt Me!, o jogo nº 1 com 593 mil jogadores ao mesmo tempo. Usamos só o formato: tudo aqui é original.
**Frase da loja:** "Choque um ovo de nuvem, crie seu Nuvlin e voe com ele pelas ilhas do céu."

## História
Acima das nuvens existe um arquipélago de ilhas flutuantes. Lá vivem os **Nuvlins**, bichinhos feitos de nuvem que nascem de ovos de céu.
Uma tempestade espalhou os ovos pelas ilhas, e cada jogador chega como **Guardião de Ninho**: acha um ovo, cuida dele até chocar e cria o filhote.
O Nuvlin cresce conforme recebe carinho. Quando fica adulto, o guardião pode voar nas costas dele.

## Enredo (a jornada do jogador)
1. **Chegada:** ganha uma ilha pequena com casa e ninho vazio, e o primeiro ovo de graça.
2. **Chocar:** alimenta, aquece e faz carinho; o ovo balança cada vez mais e choca com clarão de arco-íris.
3. **Criar:** o filhote passa por filhote, jovem, adulto e lendário, pedindo comida, banho, brincadeira e sono.
4. **Crescer junto:** no adulto o Nuvlin pode ser montado e voar para outras ilhas, como a Ilha do Arco-Íris e a do Trovão.
5. **Social:** a família adota junta, as casas recebem visitas e os jogadores trocam Nuvlins.

## Cenário
- Céu pastel (rosa e azul) com nuvens fofas passando.
- Ilhas redondas de grama com base de rocha pendurada.
- Casinhas de telhado colorido, ninhos de palha e pontes de arco-íris entre ilhas.
- Cada tipo de ilha tem uma cor: Algodão (branca), Aurora (roxa), Trovão (azul-escura com raios).

## Como se joga (laço de 5 minutos)
Pedidos do Nuvlin (fome, sujeira, tédio) → atender dá **Gotas** (moeda) → Gotas compram ovos, móveis e comida → ovo novo choca → mostra para os amigos ou troca.

## Raridade dos Nuvlins
- Comum: algodão.
- Raro: menta.
- Épico: aurora.
- Lendário: arco-íris.
- Mítico: trovão.
- Versões **Brilhante** e **Gigante** saem por fusão de 4 iguais.

## Momentos "uau"
- **O ovo que choca:** balanço, luz que cresce, clarão, cascas voando e brilhos de arco-íris (está na prévia).
- **O primeiro voo:** o Nuvlin cresce na hora e o jogador sobe nas costas dele.

## Dinheiro (Robux)
- **Passes:** Voo Duplo (2 jogadores no mesmo Nuvlin), Ninho Turbo (choca 2x mais rápido) e Casa Grande.
- **Produtos:** Nuvlin da temporada vendido direto (você vê qual vem), por exemplo o Nuvlin de Natal, e poção de crescer. Ovos só se compram com Gotas ganhas jogando: **sem sorteio pago**.
- **Loja de avatar (UGC):** chapéu de Nuvlin e mochila de nuvem.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Ovo e chocar:**
   - copie `codigo/servidor/Giro.server.luau` (sorteio por raridade no servidor);
   - copie `Giro.client.luau` (revelação: cartão, clarão ou cinema com serpente para o Lendário e o Mítico).
2. **Animação do ovo:** tween de rotação crescendo e um `PointLight` subindo (igual à prévia). Faça em `TweenService` no cliente.
3. **Pet que segue:** um `AlignPosition` e um `AlignOrientation` no Nuvlin, presos a um Attachment atrás do jogador. Veja `skills_extras/roblox-physics`.
4. **Montar e voar:**
   - um `Seat` nas costas;
   - `LinearVelocity` controlado pelo cliente;
   - o servidor valida a velocidade máxima.
5. **Casa e ilha:** use `Construir.luau` (construção mágica) ao comprar móvel ou ilha nova.
6. **Salvar:** use o padrão seguro do `Main.server.luau` do Estúdio Borrão (UpdateAsync, 3 tentativas, `semSave`).
7. **Modelo 3D do Nuvlin:**
   - faça no Blender (esferas unidas; veja `referencias/1_MODELAGEM.md`);
   - exporte em FBX;
   - o brilho do arco-íris vai no Roblox (Neon e ParticleEmitter), nunca no modelo.

## Prévia
`Ninho_das_Nuvens.mp4`. Feita no Blender com `previas_9_jogos.py -- ninho`: é uma prévia, não gravação do Roblox.
