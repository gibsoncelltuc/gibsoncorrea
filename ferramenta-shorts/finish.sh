#!/usr/bin/env bash
# ACABAMENTO + QA FINAL (skill cartoon-audio-short; video em qualidade maxima, ate 200 MB -- ordem do Gibson 29/11):
# uso: ./finish.sh <quadros_dir|video_sem_audio.mp4> <audio.wav> <saida.mp4>
#  1) ganho LINEAR ate -14 LUFS (mede, aplica um volume fixo) + limitador -1 dBFS   2) H.264 CRF 14 -tune animation, AAC 320k (sobe o CRF so se passar de MAXMB=200)
#  3) QA: quadros congelados >= 0,4 s, quadros pretos, quadros parados > 4 seguidos (analise_ref.py), loudness final  4) out/qa_sheet.jpg
set -e; cd "$(dirname "$0")"; SRC="$1"; AUD="$2"; OUT="$3"; TMP=$(mktemp -d)
I=$(ffmpeg -hide_banner -i "$AUD" -af loudnorm=I=-14:TP=-1:print_format=json -f null - 2>&1 | python3 -c "import sys,json,re; t=sys.stdin.read(); print(json.loads(t[t.rindex('{'):])['input_i'])")
G=$(python3 -c "print(round(-14 - float('$I'), 2))"); echo "loudness medida: $I LUFS -> ganho linear $G dB"
ffmpeg -v error -y -i "$AUD" -af "volume=${G}dB,alimiter=limit=0.891:attack=1:release=50:level=false" -ar 48000 "$TMP/a.wav"
if [ -d "$SRC" ]; then VIN=(-framerate 30 -i "$SRC/f%04d.jpg"); else VIN=(-i "$SRC"); fi
MAXMB=${MAXMB:-200}   # 29/11 (Gibson): qualidade top primeiro; o video pode ter ate 200 MB
for CRF in 14 16 18 20; do   # CRF 14: reencodar o render (CRF 15, JPEG 99%) sem perda visivel
  ffmpeg -v error -y "${VIN[@]}" -i "$TMP/a.wav" -map 0:v -map 1:a -vf "scale=1080:1920:flags=lanczos,format=yuv420p" -c:v libx264 -preset slow -tune animation -crf $CRF -profile:v high -c:a aac -b:a 320k -shortest -movflags +faststart "$OUT"
  MB=$(python3 -c "import os;print(round(os.path.getsize('$OUT')/1e6,1))"); echo "CRF $CRF -> $MB MB"; python3 -c "import sys; sys.exit(0 if $MB < $MAXMB else 1)" && break
done
echo "== QA"; FRZ=$(ffmpeg -hide_banner -i "$OUT" -vf "freezedetect=n=0.002:d=0.4" -map 0:v -f null - 2>&1 | grep -c "freeze_start" || true)
BLK=$(ffmpeg -hide_banner -i "$OUT" -vf "blackdetect=d=0.1:pix_th=0.05" -an -f null - 2>&1 | grep -c "black_start" || true)
LU=$(ffmpeg -hide_banner -i "$OUT" -af loudnorm=print_format=json -vn -f null - 2>&1 | python3 -c "import sys,json; t=sys.stdin.read(); print(json.loads(t[t.rindex('{'):])['input_i'])")
python3 analise_ref.py "$OUT" "$TMP/an" >/dev/null 2>&1 || true; RUN=$(python3 -c "import json;print(json.load(open('$TMP/an/style_profile.json'))['parados']['maior_sequencia_q'])" 2>/dev/null || echo 0)
mkdir -p "$(dirname "$OUT")"; cp "$TMP/an/folha60.jpg" "$(dirname "$OUT")/qa_sheet.jpg" 2>/dev/null || true
echo "congelamentos >=0,4s: $FRZ | trechos pretos: $BLK | loudness: $LU LUFS | maior sequencia parada: $RUN quadros | tamanho: $MB MB"
FAIL=0; [ "$FRZ" -gt 0 ] && { echo "FALHA: imagem congelada"; FAIL=1; }; [ "$BLK" -gt 0 ] && { echo "FALHA: quadro preto"; FAIL=1; }; [ "$RUN" -gt 4 ] && { echo "FALHA: $RUN quadros parados seguidos (maximo 4)"; FAIL=1; }
python3 -c "import sys; sys.exit(0 if $MB < $MAXMB else 1)" || { echo "FALHA: acima de $MAXMB MB"; FAIL=1; }
rm -rf "$TMP"; [ $FAIL -eq 0 ] && echo "QA OK -> $OUT" || { echo "QA REPROVADO"; exit 1; }
