# Vila Maré

**Gênero:** roleplay de cidade (vida na cidade).
**Formato que inspira:** Brookhaven RP, o maior jogo em visitas de todos os tempos (89 bilhões), com 301 mil jogadores agora.
**Frase da loja:** "Uma cidade na praia para viver a sua história: casa, carro, emprego e amigos."

## História
Vila Maré é uma cidadezinha de praia com farol, calçadão, casas coloridas e pôr do sol eterno.
Ninguém manda em ninguém: cada jogador chega, escolhe uma casa vazia e vive a vida que quiser. Pode ser:
- salva-vidas, pescador, dono do quiosque ou policial;
- surfista ou caminhoneiro;
- a família que mora na casa azul.

Toda semana o farol conta um **mistério da vila**, como o tesouro do navio afundado ou a sereia vista no píer, e todo mundo pode investigar junto.

## Enredo
- **Sem roteiro fixo:** a história é dos jogadores, como no Brookhaven.
- **O que dá ritmo:**
  - os mistérios semanais do farol (pistas espalhadas pela cidade);
  - os empregos com tarefas curtas (salvar banhista, entregar pizza, apagar incêndio);
  - o festival de sexta (luzes, fogos e palco na areia).

## Cenário
- **Orla:** mar azul, areia, coqueiros e farol listrado vermelho e branco.
- **Cidade:** avenida com faixa amarela e calçada, e uma fileira de casas em tons pastel com janelas acesas no fim da tarde.
- **Mais lugares:**
  - centro com escola, hospital, delegacia, quiosques e mercado;
  - um morro com casas grandes (de luxo);
  - o píer com barcos.

## Como se joga
- **Casa:**
  - escolher uma casa vazia no mapa (um `ProximityPrompt` na porta);
  - mobiliar no modo construção;
  - trancar ou abrir para visitas.
- **Carros:** pegar no menu, de graça; os especiais são pagos.
- **Empregos:** uniforme e ferramenta, com tarefa curta que paga **Conchas**. As Conchas servem só para enfeites, porque o roleplay básico é grátis.
- **Avatar:** roupas e crachás de profissão. Com a Loja de Avatar da skill, vira UGC de verdade.

## Momentos "uau"
- O pôr do sol com as janelas acendendo e o carro passando na orla (está na prévia).
- O farol girando na noite do mistério.
- Os fogos do festival.

## Dinheiro (Robux)
- **Passes:** Casa de Luxo no morro, Carros Especiais (conversível, trailer, carro anfíbio), Pet de Praia (caranguejo, gaivota) e Lancha.
- **Produtos:** fogos para o festival e roupas temáticas.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Cidade:**
   - as peças (casa, palmeira, carro, farol) podem ser geradas por código, como o `Mapa.luau` do terror, ou montadas no Studio;
   - a prévia (`previas_9_jogos.py`, funções `casa`, `palmeira` e `carro`) mostra as medidas.
2. **Luz de fim de tarde:** `Cinema.server.luau`, clima "pôr do sol". Janelas em Neon que acendem quando `ClockTime` passa de 17,5.
3. **Carros:**
   - use `VehicleSeat` com o chassi de exemplo do Studio;
   - o servidor cria o carro, dá `SetNetworkOwner` ao motorista e apaga o carro quando ele sai.
4. **Casa:** um `ProximityPrompt` "Morar aqui" e um atributo `Dono`. A porta só abre para o dono e os convidados.
5. **Construção mágica ao comprar móvel:** `Construir.luau`.
6. **Loja de roupas:** `LojaAvatar.server.luau` e o cliente. Ponha os IDs dos seus itens UGC no topo do arquivo.
7. **Interface de celular:** botões grandes no canto (veja `referencias/2_INTERFACE.md`).

## Prévia
`Vila_Mare.mp4`, feita no Blender com `previas_9_jogos.py -- vila`.
