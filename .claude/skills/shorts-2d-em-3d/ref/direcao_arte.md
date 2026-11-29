# Direcao de arte em NUMEROS (medidos com analise_ref.py)
Medir sempre: `python3 analise_ref.py <video> <dir>` -> folha60.jpg, camera.csv (zoom/pan/corte por quadro), style_profile.json.
## Alvos (motor principal, referencia interna aprovada: Batalha de Los Angeles, 56 s)
- quadros parados: 0 % (maximo 4 seguidos)   - zoom-in em ~35-40 % dos quadros, zoom-out ~20-25 %, pan medio ~2 px/quadro (a 270 px)
- luz: quente (R-B > 0,03); saturacao ~0,45-0,55 (terroso/oliva, sem neon)
- cortes: so em salto de lugar/tempo, com flash branco de 6 quadros; resto e movimento continuo (puxar do close para o aberto, empurrar para o objeto)
## Personagens 2D no mundo 3D
- cartao em pe (billboard em yaw), contato no chao + sombra projetada pelo sol do plano; luz quente lateral; contorno preto ~2,5 px a 1080
- nunca congelam: idle(f), piscada, cabeca balanca nas palavras fortes; acao = antecipacao -> passa do ponto -> assenta em mola
## Camera
- deslizes 18-45 quadros (smootherstep), revelacoes com easeOut, rolagem 3-5 graus no drama, tremor de 7 quadros no impacto
- DOF so em close/medio (foco nos olhos); planos abertos nitidos
## Luz por batida
- dia = normal; dourada = drama/declinio; azul-noite = explicacao; virada = musica para + batida grave + empurrao com rolagem
