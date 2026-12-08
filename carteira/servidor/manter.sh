#!/bin/bash
# Mantém o Vyx Scalp demo rodando: se o processo morreu (máquina reiniciou), sobe de novo e continua o placar de onde parou.
cd "$(dirname "$0")/.." || exit 0
pgrep -f "servidor/scalp24h.mts" >/dev/null && exit 0
mkdir -p dados-scalp
NODE_USE_ENV_PROXY=1 PASTA=./dados-scalp setsid nohup npx tsx servidor/scalp24h.mts >> dados-scalp/log.txt 2>&1 < /dev/null &
disown 2>/dev/null
echo "Vyx Scalp demo relançado"
