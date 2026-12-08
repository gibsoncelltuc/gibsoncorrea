#!/bin/bash
# Guarda o placar do Vyx Scalp demo no GitHub (se a máquina for trocada, manter.sh restaura daqui).
cd "$(dirname "$0")/.." || exit 0
[ -f dados-scalp/estado.json ] || exit 0
mkdir -p dados-salvos
cp dados-scalp/estado.json dados-scalp/RELATORIO_SCALP.md dados-salvos/ 2>/dev/null
tail -c 200000 dados-scalp/log.txt > dados-salvos/log-recente.txt 2>/dev/null
[ -f dados-diario/arb-$(TZ=America/Sao_Paulo date +%F).jsonl ] && cp dados-diario/arb-*.jsonl dados-salvos/ 2>/dev/null
cd .. || exit 0
git add carteira/dados-salvos >/dev/null 2>&1
git diff --cached --quiet && exit 0
git commit -q -m "placar do Vyx Scalp demo $(TZ=America/Sao_Paulo date '+%d/%m %H:%M')" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01HE8Dy3ZGZyV6NG3KArDCPv"
for i in 1 2 3 4; do git push -q origin HEAD 2>/dev/null && break; sleep $((2**i)); done
echo "placar salvo"
