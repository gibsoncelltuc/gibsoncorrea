# 3. Efeitos (luz de cinema, golpes, aura, construção e revelação)

## A. Luz de cinema (`Cinema.server.luau`)
O que deu o "visual de filme" do reel da ponte:
1. **Lighting.Technology = Future** (já gravado no `.rbxlx` com `<token name="Technology">4</token>`).
2. **Hora do dia baixa** (ClockTime 17,6 = fim de tarde) faz sombras longas e luz alaranjada.
3. **Atmosphere:** Density 0,33, Offset 0,25, Haze 1,6, Glare 1,2, com cor rosada e decay roxo. Isso dá profundidade, porque o fundo some na névoa.
4. **Bloom:** Intensity 1,1, Size 36, Threshold 0,92. Só o Neon e o sol brilham; o resto não estoura.
5. **SunRays:** 0,12 com Spread 0,6.
6. **ColorCorrection:** Contrast 0,12, Saturation 0,18 e uma tinta quente leve.
7. **DepthOfField leve:** FarIntensity 0,18, FocusDistance 60, InFocusRadius 70. O fundo desfoca um pouco.
8. **Clouds** no Terrain: Cover 0,55, Density 0,6.

Climas prontos: `entardecer`, `dia`, `noite_terror` (escuro, azulado, névoa 0,48, saturação negativa) e `oceano`.
O script reaproveita efeitos que já existem (`FindFirstChildOfClass`), então nunca duplica Atmosphere.

## B. Construção animada (`Construir.luau`)
1. Pega todas as BaseParts e ordena por altura (Y), de baixo para cima.
2. A peça real fica `Transparency = 1` **no lugar dela**.
3. Uma cópia Neon dourada (255,236,170) nasce acima e para trás, girada.
4. A cópia faz um tween até a posição final com `EasingStyle.Back`, que dá o "encaixe" com pequeno exagero.
5. Na chegada: faísca (ParticleEmitter:Emit(8)), a peça real volta à transparência original e a cópia some.

Use assim: `Construir.animar(modelo, 2.2)` quando o lote é comprado, ou 0,9 s para um bicho novo.

## C. Golpes (`VFX.luau`)
- `VFX.golpe(pos, cor, forca)`: clarão branco que cresce e some, anel deitado de onda de choque e faíscas (força de 0,2 a 1).
- `VFX.rastro(braco, cor)`: Trail no braço durante o soco.
- `VFX.onda(origem, tipo, alcance, aoAcertar, alvos)`: onda de energia que anda e acerta. Usa os modelos 3D se existirem.
- `VFX.corte(cf, cor, raio)`: meia-lua de katana com 9 segmentos em arco de 140°. Os segmentos acendem em sequência, 0,012 s entre um e outro, encolhem e somem em 0,28 s, e saem 26 faíscas para frente.
- Acerto do corte no servidor: o alvo precisa estar dentro do raio e na frente, com `LookVector:Dot(direção) > 0.35`, um cone de uns 140°. O corte tem recarga de 1,1 s.

## D. Auras (prêmios da roleta)
- Ficam na HumanoidRootPart: Trail (rastro), ParticleEmitter (gelo, raio, serpente, dragão) e PointLight da mesma cor.
- O jogador escolhe a aura e ela é salva. Ao renascer, o servidor recoloca a aura.

## E. Revelação de cinema com a serpente (`Giro.client.luau`, função `cinema`)
Linha do tempo:
| Tempo | O que acontece |
|---|---|
| 0 s | ColorCorrection novo: TintColor = branco misturado 55% com a cor da raridade, Contrast 0,35, Brightness -0,12, Saturation 0,3 (tween de 0,6 s) |
| 0 s | Duas faixas pretas (Frame) crescem até 12% da tela, em cima e embaixo, em 0,5 s |
| 0 s | Câmera em `Scriptable`. A cada quadro: ângulo = t·0,45, raio 34, sobe 1,2 stud/s e olha para o jogador |
| 0 a 4,2 s | **Serpente:** 30 esferas Neon, da maior para a menor (2,6 → 0,8), com 1 em cada 4 branca. A cabeça sobe em espiral `(sin(3t)·7, -6+30s, cos(3t)·7)`. Cada posição da cabeça vai para o início de uma lista; o gomo *i* usa a posição `i·3-2`, então o corpo percorre o mesmo caminho da cabeça. Uma PointLight (alcance 40) vai na cabeça |
| 0 a 3 s | Faíscas saem do buraco (Rate 120) e um anel Neon cresce e fica transparente |
| 3,3 s | Raio de luz: cilindro Neon de 220 studs que engorda de 1 para 14 em 0,35 s. A serpente encolhe, entra um clarão branco e o cartão grande do prêmio aparece |
| 6,4 s | Câmera volta ao normal; a cor, as faixas e o raio somem em 0,5 a 0,6 s. Tudo é destruído em 0,7 s |

Por que funciona: cor tingida, faixas pretas e câmera girando fazem o jogador sentir que "virou filme".
O raio vertical e o clarão marcam o instante da revelação, e o cartão pulando fecha o momento.
Reserve o efeito para Lendário e Mítico, para continuar especial.

Para adaptar: troque a serpente por outro "bicho" mudando só a fórmula da cabeça. Um dragão pode ter gomos maiores e espiral mais aberta; uma fênix pode subir reta com asas de partículas.

## F. Vídeo de prévia sem Studio (`videos/fazer_previa.py`)
- Usa Blender EEVEE com bloom 0,04 e view transform **Standard** (o Filmic desbota as cores).
- Monta as cenas: construção, katana, roleta e mundos.
- Junta os quadros com ffmpeg. No `drawtext` não use `%`, porque o ffmpeg apaga o texto.
- Comando: `blender -b -P fazer_previa.py -- construir`. Vídeos prontos em `videos/*.mp4`.
