# Modelos 3D da onda de energia (Claude + Blender + Roblox Studio)

Feitos por código no Blender (`fazer_modelos.py`), como no reel de yorusdevs. Prévia: `previa.png`.

| Arquivo | O que é |
|---|---|
| `CabecaOnda.fbx` | Cabeça da onda: núcleo com labaredas finas abrindo para trás |
| `AnelChoque.fbx` | Anel de onda de choque deixado no caminho |
| `CabecaGelo.fbx` | Cabeça de gelo: cristais pontudos em leque |

Também em `.obj`, se o importador pedir.

## Como pôr no jogo (Flop Fighters)

1. No Studio: aba **Home** (ou Avatar) > **Import 3D**, escolher os três `.fbx`.
2. No Explorer, criar uma pasta **VFXMeshes** dentro de **ReplicatedStorage** e arrastar os três modelos para dentro.
3. Deixar os nomes exatamente `CabecaOnda`, `AnelChoque` e `CabecaGelo`. Se o importador criar um Model com o MeshPart dentro, arrastar só o MeshPart.

Sem esse passo a onda também funciona, montada com peças simples do Roblox. Com os modelos, fica com a forma do vídeo.

Para mudar a forma: editar `fazer_modelos.py` e rodar `blender -b -P fazer_modelos.py`.

## Katana e pedestal (reel "da foto para espada")

Feitos em `fazer_armas.py` (`blender -b -P fazer_armas.py`). Prévia em fundo branco: `previa_armas.png`.

| Arquivo | O que é |
|---|---|
| `Katana.fbx` | Katana com lâmina curva, guarda dourada e cabo amarrado |
| `Pedestal.fbx` | Pedestal de três degraus com quatro colunas azuis e bloco onde a espada fica cravada |

Seguem a lição do reel: uma peça por arquivo e nada de fumaça ou brilho no modelo. A aura, a luz e o corte são efeitos do Roblox.

Para usar: importar os dois `.fbx` e pôr os MeshParts em **ReplicatedStorage > VFXMeshes** com os nomes `Katana` e `Pedestal`.
Entram no Flop Fighters (katana na arena) e no +1 Aura Legends (relíquia). Sem a importação, os dois jogos montam a espada e o pedestal com peças.

## Cabeça do Borrão (jogo 10, Estúdio Borrão)

Feita em `fazer_borrao.py` (`blender -b -P fazer_borrao.py`). Prévia: `previa_borrao.png`.
É uma peça só, com 6.996 triângulos: cabeça de tinta, máscara branca, olhos de torta, sorriso de dentes, cartola torta e gotas escorrendo.

Para usar: importar `Borrao.fbx` e pôr o MeshPart em **ReplicatedStorage > VFXMeshes** com o nome `Borrao`.
O jogo troca só a cabeça; o corpo continua de peças, para balançar como desenho antigo.
Se a cara aparecer virada para trás, mude `GIRO_MALHA` para `math.pi` no começo do bloco da malha em `Monstro.luau`.
Sem a importação, o monstro é montado inteiro com peças.
