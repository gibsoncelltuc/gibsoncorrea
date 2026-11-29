#!/usr/bin/env bash
# EMPACOTAMENTO < 30 MB (regra do Gibson): zip da ferramenta SEM lixo (out/, ckpt/, stories/, logs/, quadros, caches, .blend temporarios, folhas de debug).
# Se passar de 30 MB, divide em partes (codigo + bibliotecas 3D em blocos) e cada parte fica < 30 MB.
# uso: ./empacotar.sh [destino_dir]   -> ferramenta_parte1.zip, ferramenta_parte2.zip ...
set -e; cd "$(dirname "$0")"; D="${1:-/tmp/pacote_ferramenta}"; rm -rf "$D"; mkdir -p "$D"; LIM=29000000
EXC=(-x 'out/*' 'ckpt/*' 'stories/*' 'logs/*' 'node_modules/*' '*/frames/*' '*.blend1' '*.blend' '__pycache__/*' '*/__pycache__/*' '*.pyc' 'videos_prontos/*' 'tools_dev/*' '*.part' '*precheck*.jpg' '*storyboard*.jpg' 'web/assets/*')
zip -qr -9 "$D/ferramenta_parte1.zip" . "${EXC[@]}"
echo "parte1 (codigo, docs, blender, mapas, fontes): $(du -h "$D/ferramenta_parte1.zip" | cut -f1)"
# bibliotecas 3D em blocos < 29 MB (zip por arquivo, enche ate o limite)
n=2; cur="$D/ferramenta_parte$n.zip"
find web/assets -type f | sort | while read -r f; do
  zip -q -9 "$cur" "$f"; sz=$(stat -c %s "$cur")
  if [ "$sz" -gt $LIM ]; then zip -q -d "$cur" "$f" >/dev/null; n=$((n + 1)); cur="$D/ferramenta_parte$n.zip"; zip -q -9 "$cur" "$f"; fi
done
FAIL=0; for z in "$D"/*.zip; do s=$(stat -c %s "$z"); printf "%s %.1f MB\n" "$(basename "$z")" "$(echo "$s/1000000" | bc -l)"; [ "$s" -ge 30000000 ] && FAIL=1; done
[ $FAIL -eq 0 ] && echo "PACOTE OK: todas as partes < 30 MB em $D" || { echo "FALHA: parte >= 30 MB"; exit 1; }
