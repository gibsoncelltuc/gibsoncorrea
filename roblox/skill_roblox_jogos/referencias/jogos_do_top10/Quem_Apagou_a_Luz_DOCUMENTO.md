# Quem Apagou a Luz?

**Gênero:** dedução social (sobrevivência em rodada curta).
**Formato que inspira:** Murder Mystery 2, com 139 mil jogadores. A nossa versão **não tem morte nem sangue**: quem é pego vira estátua de pedra.
**Frase da loja:** "Jantar na mansão, as luzes apagam e alguém vira estátua. Descubra quem foi antes que apaguem você!"

## História
O excêntrico Barão Vela convida 12 pessoas para um jantar na Mansão Lampião, na noite da tempestade.
Entre os convidados está o **Apagador**, alguém que roubou o Castiçal Encantado. Cada vez que a luz apaga, o castiçal transforma um convidado em **estátua de pedra**.
O mordomo entrega a um convidado a **Lanterna da Verdade**: quem a tem é o **Detetive** e pode iluminar o culpado. Se iluminar o Apagador, o feitiço se quebra e todas as estátuas voltam ao normal.

## Enredo (uma rodada de 3 a 4 minutos)
1. **Sorteio secreto:** 1 Apagador, 1 Detetive e o resto convidados. Cada um vê o papel na tela.
2. **Investigação com a luz acesa:**
   - os convidados juntam **pistas** (pegadas de cera, luva perdida, retrato que mudou);
   - o Apagador finge ser inocente.
3. **Apagão (a cada 40 s, 8 s de escuro):**
   - o Apagador pode encostar o castiçal em alguém, que vira estátua;
   - os outros podem se esconder ou acender velas.
4. **Fim da rodada:**
   - o Detetive acerta o Apagador com a Lanterna (todos ganham);
   - ou o Apagador transforma todo mundo (ele ganha);
   - ou o relógio chega à meia-noite (os convidados ganham).
5. **Detetive errou?** Se iluminar um inocente, perde a lanterna, e ela cai no chão para outro pegar.

## Cenário
- Mansão vitoriana à noite: sala de jantar com mesa comprida, toalha branca, velas e lustre dourado.
- Papel de parede vinho, quadros que olham, janelas com lua azul e chuva.
- Outros mapas por rodada: Trem Noturno, Teatro Abandonado e Hotel na Neve.

## Momentos "uau"
- **O apagão:** as luzes piscam e apagam; quando voltam, alguém virou estátua e todos se assustam (está na prévia).
- **O holofote vermelho:** passeia pelos suspeitos na hora de votar (está na prévia).

## Dinheiro (Robux)
- **Passes:**
  - Papel de Detetive mais vezes (só aumenta a chance, sem pagar para ganhar);
  - Efeitos de Estátua (ouro, cristal, chocolate);
  - Lanternas e Castiçais com visual especial.
- **Coleção:** efeitos vendidos direto na vitrine. A roleta da skill só gira com giros ganhos jogando, **nunca vendidos**.

## Como fazer com a skill (`skill_roblox_jogos/`)
1. **Rodadas:**
   - copie o laço de rodada do `codigo/terror/Main.server.luau` (intervalo, início, fim e `pcall`);
   - troque o monstro pelo sorteio de papéis.
2. **Apagão:** a função `cacada()` do mesmo arquivo já apaga as luzes com aviso e contagem. Mude o texto para "AS LUZES VÃO APAGAR!".
3. **Virar estátua:**
   - no servidor: o Apagador usa o castiçal (Tool) e o servidor confere a distância e se está escuro;
   - o alvo fica `Anchored`, as partes ganham `Material.Slate` cinza e `Humanoid.WalkSpeed = 0`.
4. **Lanterna da Verdade:** um raio (`Workspace:Raycast`) do Detetive até o alvo, validado no servidor. Use a `SpotLight` da lanterna do Borrão.
5. **Holofote na votação:** uma `SpotLight` vermelha num Part que gira com tween entre os suspeitos.
6. **Interface:**
   - cartão de papel com revelação, usando o clarão do `Giro.client.luau`;
   - letreiro "QUEM FOI?".
7. **Mapa:** peças da mansão geradas por código com `Mapa.luau` (troque as cores e os móveis, como sugere `4_TERROR.md`).

## Prévia
`Quem_Apagou_a_Luz.mp4`, feita no Blender com `previas_9_jogos.py -- luz`.
