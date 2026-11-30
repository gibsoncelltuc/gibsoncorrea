#!/usr/bin/env bash
# VERSAO DE ENTREGA (30/11, Gibson nao conseguia baixar o EP 2 de 166 MB no celular): mantem o master (CRF 14-18) e gera out/entrega/<nome>.mp4
# em H.264 2 passadas a ~6,4 Mbps (pico 9) + AAC 192k -> ~50 MB por minuto, visualmente igual (o YouTube recomenda ~8 Mbps para 1080p30 e recomprime tudo).
# uso: ./entrega.sh <id>
set -e; cd "$(dirname "$0")"; ID="$1"; SRC=$(ls out/$ID/*.mp4 | grep -v '\.fin\.mp4' | head -1); N=$(basename "$SRC"); mkdir -p out/entrega; T=$(mktemp -d)
E="-c:v libx264 -preset slow -tune animation -b:v 6400k -maxrate 9000k -bufsize 12000k -passlogfile $T/p"
nice -n 10 ffmpeg -v error -y -i "$SRC" $E -pass 1 -an -f null /dev/null
nice -n 10 ffmpeg -v error -y -i "$SRC" $E -pass 2 -c:a aac -b:a 192k -movflags +faststart "out/entrega/$N"
rm -rf "$T"; echo "entrega: out/entrega/$N ($(python3 -c "import os;print(round(os.path.getsize('out/entrega/$N')/1e6,1))") MB)"
