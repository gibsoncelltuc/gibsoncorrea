#!/bin/bash
# Mantém o Vyx Scalp demo rodando: se o processo morreu (máquina reiniciou), sobe de novo e continua o placar de onde parou.
cd "$(dirname "$0")/.." || exit 0
# Testes de alta frequência em andamento (hft-ativo*.env: PASTA, SO_ESTILO, ATE, SAIDA, SEM_STOP_DIA): se a máquina reiniciou, retoma de onde parou.
for env in hft-ativo*.env; do
  [ -f "$env" ] || continue
  PASTA=; SO_ESTILO=; ATE=; SAIDA=; SEM_STOP_DIA=
  . "./$env"
  pid=$(cat "$PASTA/pid" 2>/dev/null)
  if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then continue; fi
  if [ "$(date -u +%s)" -lt "$(date -u -d "$ATE" +%s)" ]; then
    NODE_USE_ENV_PROXY=1 CONTINUAR=1 PASTA="$PASTA" SO_ESTILO="$SO_ESTILO" ATE="$ATE" SAIDA="$SAIDA" SEM_STOP_DIA="$SEM_STOP_DIA" setsid nohup npx tsx servidor/hft.mts >> "$PASTA.log" 2>&1 < /dev/null &
    disown 2>/dev/null
    echo "$(date -u +%H:%M:%S) [retomou] teste de alta frequência depois de reinício" >> "$PASTA.log"
    echo "alta frequência retomada ($PASTA)"
    sleep 2
  fi
done
pgrep -f "servidor/scalp24h.mts" >/dev/null && exit 0
mkdir -p dados-scalp
[ -f dados-scalp/estado.json ] || cp dados-salvos/estado.json dados-scalp/ 2>/dev/null # máquina nova: volta o placar salvo
NODE_USE_ENV_PROXY=1 PASTA=./dados-scalp setsid nohup npx tsx servidor/scalp24h.mts >> dados-scalp/log.txt 2>&1 < /dev/null &
disown 2>/dev/null
echo "Vyx Scalp demo relançado"
