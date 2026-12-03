# Ladeira Louca

**Gênero:** corrida (esporte e corrida), com boneco de pano.
**Formato que inspira:**
- Esporte e corrida: 191 mil jogadores.
- O gênero que mais sobe agora é o boneco de pano: Hyper Realistic Ragdoll tem 77 mil jogadores com só 33 dias.
- Na nossa medição, "batida de carro" tem 17% de entrada para jogos novos, e boneco de pano tem 19%.

**Frase da loja:** "Corrida de kart morro abaixo! Pule na rampa, bata na barreira e voe até o feno."

## História
Na cidadezinha de Pico Torto, todo sábado acontece a **Descida Maluca**: qualquer um monta um kart de caixote e desce a ladeira mais íngreme do mundo.
Ganha quem chega primeiro, mas a torcida ama mesmo quem **capota com estilo**. Por isso tem dois troféus:
- o **Troféu Relâmpago**, para o mais rápido;
- o **Troféu Capotagem**, para o voo mais bonito.

## Enredo
- **Pistas novas a cada semana:**
  - Ladeira da Padaria;
  - Morro da Neve;
  - Vulcão de Lava (de mentira);
  - Cidade Vertical;
  - a Ladeira Infinita.
- **Campeonato de 3 corridas** com pódio no fim.
- **Oficina:** montar e pintar o kart, com rodas, motor de foguete e asas.

## Cenário
- Morro verde de céu azul com pista de asfalto, zebras vermelhas e brancas e árvores dos lados.
- Rampa laranja de pulo e barreiras de obstáculo.
- Montes de feno para cair macio e chegada com faixa xadrez.

## Como se joga
- **A corrida:**
  - 8 jogadores descem juntos;
  - a gravidade faz o kart acelerar;
  - os botões são virar, frear e turbo.
- **Batida:** bateu forte, o piloto **voa como boneco de pano**, rola e cai. Ele volta ao kart em 3 s.
- **Pontos de estilo** por:
  - altura do pulo;
  - giros no ar;
  - distância do voo;
  - cair no feno.
- **Recompensa:** moedas por posição e por estilo, para gastar em peças e visuais.

## Momentos "uau"
- **A capotagem:** o kart amarelo bate na barreira, gira, e o piloto voa rodando até o feno, com "CAPOTOU! +50 ESTILO" na tela (está na prévia).
- **A rampa:** os karts saem do chão juntos (está na prévia).

## Dinheiro (Robux)
- **Passes:** Turbo Duplo, Kart Foguete, Asa-Delta (planar depois do voo) e Garagem VIP.
- **Produtos:** pinturas e adesivos vendidos direto e pacote de pistas da semana. Não existe sorteio pago.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Boneco de pano:** comece do jogo 5 (Flop Fighters) em `projeto_completo/ragdoll/`. Ele já transforma o Motor6D em `BallSocketConstraint` e levanta o jogador de volta.
2. **Kart:**
   - `VehicleSeat` com 4 rodas (`HingeConstraint` motor);
   - o morro faz o resto;
   - turbo é um `LinearVelocity` curto.
   - Veja `skills_extras/roblox-physics`.
3. **Batida:**
   - o evento `Touched` da barreira ou a velocidade que cai de repente no servidor;
   - o piloto sai do assento;
   - aplica-se `AssemblyLinearVelocity` para cima e para a frente, e vira ragdoll.
4. **Pontos de estilo:** o servidor mede a altura máxima e o tempo no ar. O texto pula na tela com `UIScale` e `EasingStyle.Back` (igual à contagem do terror).
5. **Corrida:** largada com contagem 3-2-1 (reaproveite a contagem do terror), checkpoints e pódio.
6. **Câmera atrás do kart** e tremor na batida (`skills_extras/game-feel`).
7. **Pistas:** feitas no Studio com peças, ou geradas por código como o `Mapa.luau` (lista de trechos: reto, curva, rampa, barreira).

## Prévia
`Ladeira_Louca.mp4`, feita no Blender com `previas_9_jogos.py -- ladeira`.
