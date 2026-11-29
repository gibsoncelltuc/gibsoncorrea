#!/usr/bin/env bash
# usage: ./make_video.sh <id>   (videos/<id>/beats.json) -> out/<id>/<Titulo>.mp4
# Tudo automatico e RETOMAVEL: cada etapa grava um selo em stories/<id>/stages/ (apague o selo para refazer so' aquela etapa; apague stories/<id>/DONE para refazer tudo).
# Apos cada etapa o progresso e' salvo no git (ckpt.sh). O render e' feito em trechos de 150 quadros (render_pool.mjs) que tambem sao pontos de retomada.
# Codigos de saida: 0 pronto | 1 erro/gate reprovou | 75 pausado pela trava de seguranca (relance para continuar de onde parou)
set -e; cd "$(dirname "$0")"; ID="$1"; mkdir -p logs out/$ID stories/$ID/stages; L=logs/make_$ID.log
[ -f stories/$ID/DONE ] && { echo "$ID ja pronto"; exit 0; }
# DISCO: com menos de 4 GB livres, apaga os quadros soltos dos videos JA PRONTOS (o mp4 e os trechos ficam; so' o refazer.sh por cena deixa de valer para eles -> use refazer_tudo.sh). Disco cheio derruba o render com "erro de pagina".
if [ "$(df -Pm . | awk 'NR==2{print $4}')" -lt 4000 ]; then for d in out/*/frames; do [ -d "$d" ] || continue; v=$(basename "$(dirname "$d")"); if [ "$v" != "$ID" ] && [ -f "stories/$v/DONE" ]; then rm -rf "$d"; fi; done; rm -rf /root/.cache/pip; echo "$(date +%T) disco baixo: quadros de videos prontos apagados ($(df -Ph . | awk 'NR==2{print $4}') livres)"; fi
log() { echo "$(date +%T) $*" | tee -a $L; }
st() { [ -f stories/$ID/stages/$1 ]; }; mark() { date +%s > stories/$ID/stages/$1; bash ckpt.sh $ID "etapa $1" >/dev/null 2>&1 || true; }
j() { python3 -c "import json;print(json.load(open('stories/$ID/meta.json'))['$1'])"; }
python3 mkvideo.py $ID >> $L 2>&1
VOICE=$(j voice); RATE=$(j rate); T=$(j file)
if st voice && [ -f stories/$ID/voice.mp3 ] && [ ! -f stories/$ID/work/phrases.json ]; then log "refazendo so a temporizacao (work/ ausente)"; (cd stories/$ID && python3 ../../timing.py voice.mp3 script.txt --out work >> ../../$L 2>&1); fi
if ! st voice || [ ! -f stories/$ID/voice.mp3 ]; then log "voz"; rm -f stories/$ID/voice.mp3; ./produce_voice.sh $ID "$VOICE" "$RATE" >> $L 2>&1; mark voice; fi
if [ -f stories/$ID/VOICE_PLACEHOLDER ] && [ "${ALLOW_TEST_VOICE:-0}" != "1" ]; then log "PARADO: voz de TESTE (espeak, robotica). NAO se entrega video assim. Conserte a rede/certificado do edge-tts (veja OPERACAO.md) e apague stories/$ID/stages/voice e stories/$ID/voice.mp3"; rm -f stories/$ID/stages/voice; exit 3; fi
python3 mkvideo.py $ID >> $L 2>&1   # de novo, com a voz pronta: a folha 3 sai com o instante exato de cada acao
if ! python3 verificar_pesquisa.py $ID >> $L 2>&1; then log "BLOQUEADO: pesquisa historica com fontes e/ou cenario exclusivo faltando (ordem do Gibson 29/11) -- veja $L"; tail -8 $L; exit 1; fi
if ! python3 verificar_folhas.py $ID >> $L 2>&1; then log "BLOQUEADO: as 3 folhas nao foram lidas/seguidas (veja $L)"; tail -6 $L; exit 1; fi; log "3 folhas lidas e seguidas"
if ! st style; then log "estilo (autoajuste)"; python3 autostyle.py $ID >> $L 2>&1 || log "AVISO: estilo nao convergiu"; mark style; fi
if ! st fit; then log "enquadramento"; ./fit.sh $ID >> $L 2>&1; mark fit; fi
if ! st gate; then
  ./gate_all.sh $ID; G=logs/gate_$ID.txt
  if ! { grep -q "camera OK" $G && grep -q "ALL TAKES OK" $G && grep -q "STYLE OK" $G; }; then log "GATE FALHOU (veja $G)"; cat $G >> $L; exit 1; fi
  mark gate
fi
# FISICA E CARTA (ordem do Gibson 29/11): nenhum personagem cortado pela borda da carta, com pe enterrado, flutuando ou atravessando objeto
if [ "${PULA_FISICA:-0}" != 1 ]; then log "fisica (pe no chao, nada atravessando, nada cortado) -- roda sempre: depende da cena atual"; ./build3.sh $ID >/dev/null 2>&1
  if ! DET=1 node edgecheck.mjs 3 > logs/fisica_$ID.txt 2>&1; then log "BLOQUEADO: FISICA/CARTA (veja logs/fisica_$ID.txt): mude a posicao/caminho do personagem ou o plano"; grep -v "^f" logs/fisica_$ID.txt | tail -8; exit 1; fi; fi
# STORYBOARD OBRIGATORIO (ordem do Gibson 19/11): antes do render completo, o video inteiro vira storyboard e ESPERA aprovacao (./aprovar_storyboard.sh <id>)
H3=$(python3 -c "import json;print(json.load(open('stories/$ID/folhas.json'))['hash_producao'])")
if [ "$(cat stories/$ID/STORYBOARD_OK 2>/dev/null)" != "$H3" ]; then
  if [ ! -f stories/$ID/storyboard.jpg ] || [ "$(cat stories/$ID/storyboard.hash 2>/dev/null)" != "$H3" ]; then log "storyboard (video inteiro, 1 quadro a cada ~1,5 s)"; ./prechecar.sh $ID >> $L 2>&1 && cp stories/$ID/precheck.jpg stories/$ID/storyboard.jpg && echo "$H3" > stories/$ID/storyboard.hash && { log "grade de acoes (1 quadro no instante de cada acao da folha 3)"; ./prechecar.sh $ID acoes >> $L 2>&1; }; fi
  touch stories/$ID/AGUARDA_STORYBOARD; log "AGUARDANDO APROVACAO DO STORYBOARD: abra stories/$ID/storyboard.jpg, confira com a folha 3 e rode ./aprovar_storyboard.sh $ID"; exit 76
fi
rm -f stories/$ID/AGUARDA_STORYBOARD
# trechos ja renderizados de OUTRA versao das folhas nao servem: apaga e renderiza de novo (nunca juntar quadro antigo no video novo)
if [ "$(cat ckpt/$ID/folha3.hash 2>/dev/null)" != "$H3" ]; then rm -rf ckpt/$ID out/$ID/frames; mkdir -p ckpt/$ID; echo "$H3" > ckpt/$ID/folha3.hash; log "trechos antigos descartados (versao nova das folhas)"; fi
./build3.sh $ID >/dev/null 2>&1; python3 verificar_folhas.py $ID --render >> $L 2>&1 || { log "BLOQUEADO: o render nao carrega a folha 3"; exit 1; }; N=$(python3 -c "import json;print(json.load(open('stories/$ID/work/phrases.json'))['frames30'])")
./snap.sh $ID $N >> $L 2>&1; (cd stories/$ID && python3 ../../caps.py >/dev/null)
log "render $N quadros (trechos de 150, retomavel)"
set +e; node render_pool.mjs $ID $N >> $L 2>&1; RC=$?; set -e; tail -3 $L
[ $RC -eq 75 ] && { log "PAUSADO pela trava de seguranca; relance run_queue.sh para continuar"; exit 75; }
[ $RC -ne 0 ] && { log "render incompleto (codigo $RC)"; exit 1; }
./assemble.sh $ID "$T" >> $L 2>&1
# ACABAMENTO OBRIGATORIO (29/11): -14 LUFS, limitador, MP4 < 30 MB e QA (congelado/preto/> 4 quadros parados) -- reprovou = nao entrega
ffmpeg -v error -y -i "out/$ID/$T.mp4" -vn -ac 2 -ar 48000 stories/$ID/work/final_audio.wav && if ./finish.sh "out/$ID/$T.mp4" stories/$ID/work/final_audio.wav "out/$ID/$T.fin.mp4" >> $L 2>&1; then mv "out/$ID/$T.fin.mp4" "out/$ID/$T.mp4"; log "acabamento OK ($(du -h "out/$ID/$T.mp4" | cut -f1))"; else log "ACABAMENTO REPROVOU (veja $L)"; tail -6 $L; exit 1; fi
./review_video.sh out/$ID/$T.mp4 out/$ID/review | tee -a $L
touch stories/$ID/DONE; bash ckpt.sh $ID "pronto" >/dev/null 2>&1 || true; log "PRONTO out/$ID/$T.mp4 (+ out/$ID/review_sheet.jpg)"
