# 1. Modelagem 3D (Blender por código e importação no Roblox)

## Fluxo usado (como no reel "IA pesquisa a referência, faz o plano e o Blender modela")
1. **Referência:** descreva o objeto em partes simples, por exemplo "lâmina curva + guarda dourada + cabo amarrado".
2. **Plano:** liste cada parte com forma, medida e cor antes de modelar.
3. **Blender por código:** um script Python (`bpy`) cria as partes com primitivas (cubo, cilindro, cone, toro), aplica Bevel e materiais e exporta FBX e OBJ.
   - Comando: `blender -b -P fazer_armas.py`. Funciona até sem tela (headless).
4. **Prévia:** o script renderiza um PNG em fundo branco para conferir antes de importar (`previa_armas.png`).
5. **Importar:** no Studio, Home > Import 3D > escolher o `.fbx`. Coloque em `ReplicatedStorage/VFXMeshes` com o nome exato que o código procura (`Katana`, `Pedestal`, `CabecaOnda`...).
6. **Plano B no código:** se o modelo não existir, o script monta o objeto com Parts. O jogo nunca quebra por falta do modelo.

## Regras
- **Uma peça por arquivo** (lição do reel de yorusdevs). Arma, suporte e efeito são separados, e cada um ganha o próprio brilho no Roblox.
- **Nada de brilho no modelo.** Material simples e cor sólida. Neon, PointLight e partículas são colocados pelo script, assim a cor muda por raridade sem refazer o modelo.
- **Até 10 mil triângulos por MeshPart** (limite do Roblox). Peças pequenas com Bevel de 1 a 2 segmentos bastam.
- **Escala:** 1 unidade do Blender = 1 stud. Uma katana tem uns 5 studs de comprimento.
- **Orientação:** o comprimento da arma fica no eixo X, com o cabo na origem, para ela encaixar na mão (`RightGripAttachment`).
- **Pivô no ponto de pegada.** No script, mova a origem para o cabo antes de exportar.
- Exporte com `apply_scale_options='FBX_SCALE_ALL'` e `use_selection=True` (só a peça daquele arquivo).

## Arquivos
- `blender/fazer_armas.py`: Katana (lâmina curva feita com várias seções, guarda dourada e cabo com faixas) e Pedestal (3 degraus, 4 colunas azuis com cones dourados e bloco central com anel).
- `blender/fazer_modelos.py`: efeitos 3D da onda de energia (CabecaOnda, AnelChoque, CabecaGelo).
- `blender/*.fbx`: prontos para importar.
- `blender/LEIA.md`: passo a passo da importação.

## Pedir modelo novo para a IA (modelo de pedido)
"Escreva um script Blender 4 (bpy, sem interface) que crie <OBJETO> com estas partes: <lista com forma, medida em studs e cor>. Use só primitivas, Bevel de 2 segmentos, no máximo 8 mil triângulos, pivô em <PONTO>, sem emissão. Exporte <Nome>.fbx (apply_scale_options FBX_SCALE_ALL) e renderize previa.png em fundo branco com EEVEE."

## Cenário (mundos)
As ilhas dos mundos são montadas no próprio Roblox com Parts (`Mundos.server.luau`): chão de 420 studs, 60 árvores do tema, baús e portal de volta.
É mais leve que um mapa importado e muda de tema por tabela (`TEMAS`).
