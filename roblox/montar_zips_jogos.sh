#!/bin/bash
# Faz um zip por jogo (menos de 30 MB cada): vídeo de prévia + documento do jogo + estudo do top 10 + script do Blender + a skill universal.
# Uso: cd roblox && bash montar_skill.sh && bash montar_zips_jogos.sh
set -e
cd "$(dirname "$0")"
OUT=entregas; mkdir -p $OUT
for J in Ninho_das_Nuvens Esteira_dos_Esquisitos Vila_Mare Mares_de_Ambar Quem_Apagou_a_Luz Mina_dos_Bichinhos \
	Jardim_em_Guerra Duelo_Relampago Ladeira_Louca Estudio_Borrao; do
	T=$(mktemp -d); D=$T/$J; mkdir -p $D/previa_blender
	cp jogos_novos/$J/$J.mp4 jogos_novos/$J/${J}_DOCUMENTO.md jogos_novos/ESTUDO_TOP10_DEZ2026.md $D/
	cp projeto/previas/fazer_previa.py projeto/previas/previas_9_jogos.py projeto/previas/montar_videos_jogos.py projeto/previas/montar_video_terror.sh $D/previa_blender/
	cp -r skill_roblox_jogos $D/
	cat > $D/LEIA_PRIMEIRO.md <<EOF
# $J

1. **$J.mp4**: prévia do jogo, feita no Blender. Não é gravação do Roblox.
2. **${J}_DOCUMENTO.md**: história, enredo, cenário, como se joga, raridades, momentos "uau", dinheiro e o passo a passo para montar o jogo com a skill.
3. **ESTUDO_TOP10_DEZ2026.md**: o estudo dos 10 jogos mais jogados do Roblox, que deu origem a este jogo.
4. **skill_roblox_jogos/**: a skill universal. É a mesma para os 10 jogos e tem código Luau, jogos prontos (.rbxlx), Blender, efeitos e guias.
   - Para usar em outra sessão do Claude Code, copie a pasta para \`.claude/skills/\`.
   - Diga: "use a skill roblox-jogos e o documento $J para montar o jogo".
5. **previa_blender/**: o script que fez o vídeo. Rode com \`blender -b -P previas_9_jogos.py -- <cena>\` e depois \`python3 montar_videos_jogos.py <cena>\`.
EOF
	rm -f $OUT/$J.zip
	(cd $T && zip -qr -9 $OLDPWD/$OUT/$J.zip $J)
	rm -rf $T
	ls -la $OUT/$J.zip | awk '{printf "%s %.1f MB\n", $9, $5/1048576}'
done
