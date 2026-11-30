#!/usr/bin/env bash
# ESTEIRA (30/11): roda os videos em sequencia, UM POR VEZ no motor (web/ e' compartilhado), cada um ate o storyboard ou ate o fim se ja aprovado.
# uso: nohup ./esteira.sh ww2en ww1en ruaen euairan > logs/esteira.log 2>&1 &
cd "$(dirname "$0")"
for ID in "$@"; do
  while pgrep -f "make_video.sh" >/dev/null; do sleep 20; done
  echo "$(date +%H:%M:%S) >>> $ID"; [ -f stories/$ID/DONE ] && { echo "$ID ja pronto"; continue; }
  ./make_video.sh $ID > logs/make_$ID.out 2>&1; echo "$(date +%H:%M:%S) <<< $ID saiu com $? : $(tail -1 logs/make_$ID.out)"
done
