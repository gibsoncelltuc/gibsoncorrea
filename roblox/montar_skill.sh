#!/bin/bash
# Monta a pasta skill_roblox_jogos/ e os zips skill_roblox_jogos_parteN.zip (até ~23 MB cada; para levar a outra sessão do Claude).
# Uso: cd roblox && bash montar_skill.sh
set -e
cd "$(dirname "$0")"
S=skill_roblox_jogos
P=projeto
# peças avulsas
mkdir -p $S/codigo/servidor $S/codigo/cliente $S/codigo/terror $S/blender $S/videos $S/referencias/quadros_dos_reels $S/jogos_prontos $S/skills_extras
cp $P/motor/src/server/{Cinema.server.luau,Construir.luau,Giro.server.luau,Mundos.server.luau,Reliquia.server.luau} $S/codigo/servidor/
cp $P/ragdoll/src/server/VFX.luau $S/codigo/servidor/
cp $P/ragdoll/src/server/Main.server.luau $S/codigo/servidor/Exemplo_Katana_FlopFighters.server.luau
cp $P/motor/src/client/Giro.client.luau $S/codigo/cliente/
cp $P/borrao/src/server/{Mapa.luau,Monstro.luau,Main.server.luau} $P/borrao/src/client/Main.client.luau $S/codigo/terror/
# jogos, modelos e vídeos
cp $P/abrir_no_studio/*.rbxlx $S/jogos_prontos/
cp $P/modelos3d/* $S/blender/
cp $P/previas/*.py $P/previas/*.mp4 $S/videos/
# código-fonte completo dos 10 jogos (sem os quadros soltos das prévias)
rm -rf $S/projeto_completo
cp -r $P $S/projeto_completo
rm -rf $S/projeto_completo/previas/quadros $S/projeto_completo/abrir_no_studio
# referências: guias, reels analisados e folhas de quadros em resolução cheia
cp REELS_ANALISADOS.md RETOMAR.md CATALOGO_ROBLOX.md LACUNAS_ROBLOX.md $S/referencias/
rm -f $S/referencias/*.jpg
cp evidencias/*.png $S/referencias/quadros_dos_reels/
# os 10 jogos do estudo do top 10 (documentos; os vídeos vão no zip de cada jogo)
mkdir -p $S/referencias/jogos_do_top10
cp jogos_novos/ESTUDO_TOP10_DEZ2026.md jogos_novos/*/*_DOCUMENTO.md $S/referencias/jogos_do_top10/
# lançamento dos 19 jogos: plano, textos, capas e ícones
rm -rf $S/lancamento; cp -r lancamento $S/lancamento; rm -rf $S/lancamento/__pycache__
# skills de apoio
for k in router roblox-luau roblox-ui roblox-datastores roblox-networking roblox-simulator-economy roblox-studio-workflow \
	roblox-characters roblox-physics game-feel game-ui-ux game-ai audio-design camera-systems level-design procedural-gen \
	performance-optimization save-systems create-game-assets _gamedev-skills-licenca; do
	rm -rf $S/skills_extras/$k
	cp -r ../.claude/skills/$k $S/skills_extras/ 2>/dev/null || true
done
rm -f $S.zip
python3 montar_partes.py
