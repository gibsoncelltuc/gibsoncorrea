---
name: shorts-2d-em-3d
description: Fabrica de Shorts do Gibson (ferramenta-shorts) no estilo "personagens 2D planos com contorno preto em cenario 3D real" (historias reais e absurdas, Guerra do Porco). Fluxo completo historia -> roteiro com formula de retencao -> plano visual numerico -> render sem audio -> narracao -> mixagem travada na voz -> acabamento em qualidade maxima (CRF 14, ate 200 MB) com QA. Use para qualquer video da fabrica, piloto novo ou calibracao de estilo.
---
# Shorts 2D em 3D (ferramenta-shorts v13)
Responda em portugues, curto e honesto. Leia antes: `ferramenta-shorts/MANUAL_SONNET.md`, `MODO_DE_ACAO_DEFINITIVO.md` e os arquivos de `ref/` desta skill.

## Regras que nunca mudam
- Toda frase da narracao APARECE na tela no instante da palavra (reacao 0-3 quadros antes). `verificar_modo_acao.py` e `auditar_narracao.py` travam.
- Nada parado: nenhuma sequencia > 4 quadros sem movimento (camera sempre viva). `finish.sh` reprova.
- Personagem 2D sempre com sombra no chao coerente com o sol; luz quente; contorno preto; paleta terrosa/oliva (sem neon).
- Mixagem: musica e efeitos a -6 dB da voz (`mix.py`). Final -14 LUFS, pico -1 dBFS, MP4 em qualidade maxima (CRF 14, ate 200 MB) (`finish.sh`). Pacote zip da ferramenta < 30 MB.
- Historias e personagens originais; nada de copiar plano a plano de outro criador.

## Regras do Gibson de 29/11 (travam o render)
- PESQUISA HISTORICA obrigatoria assim que o tema e decidido: `python3 pesquisa_historica.py <id>` (beats.json "pesquisa": wiki, imagens, chaves) -> preencher `referencias/<id>/folha4_pesquisa.md` (geografia, cenarios, ambientacao com paleta hex, vestimentas, objetos, veiculos, animais, utensilios, tudo com [fonte]) e revisar o moodboard.
- CENARIO INEDITO: proibido reaproveitar cenario de video anterior. Cada video cria `web/sets/v_<id>.js` (cenarios v_<id>_*) e modelos `kit/v_<id>_*` (blender/v_<id>.py) a partir da pesquisa.
- `python3 verificar_pesquisa.py <id>` tem que dar PESQUISA/CENARIO OK.
- TODA correcao feita num video vira regra da ferramenta no mesmo momento e entra em `LICOES_VIVAS.md`.

## Fluxo (cada etapa so avanca com o teste da anterior aprovado)
1. **Historia**: se o Gibson nao trouxe, ofereca 10 ideias (titulo 5-8 palavras, gancho-paradoxo, virada, 2-3 grandes momentos visuais, "verdade ou lenda" checado na web).
2. **Roteiro** com a formula de `ref/roteiro.md`; passe `python3 roteiro_formula.py roteiro.txt --dur <s>` (precisa sair ROTEIRO OK).
3. **Plano visual numerico** (beats.json): 1 plano por frase, com camera (tipo, inicio/fim, zoom), luz (dia/dourada/noite), personagens/expressoes, objeto heroi, efeito+som. Use os numeros de `ref/direcao_arte.md`.
4. **Narracao**: voz do Gibson (upload), ElevenLabs (conector) ou edge-tts/Voicebox local. Velocidade alvo 2,9-3,4 palavras/s. `timing.py` alinha frase a frase.
5. **Render sem audio** pela fila (`run_queue.sh`): folhas 1/2/3, storyboard obrigatorio (olhar + `aprovar_storyboard.sh`), render.
6. **Som**: `audio_cb.py`/`audio_story.py` geram musica (CC0 em `assets_audio/`) e efeitos; `python3 mix.py voz musica sfx mix.wav`.
7. **Acabamento**: `./finish.sh <quadros> mix.wav saida.mp4` -> QA OK obrigatorio (sem congelamento, sem preto, <= 4 quadros parados, -14 LUFS, video ate 200 MB).
8. **Conferencia**: `python3 analise_ref.py saida.mp4` e comparar com o perfil da referencia (`ref/direcao_arte.md`); olhar a folha60. So entao entregar (SendUserFile).

## Calibracao (antes de congelar a skill) -> `ref/calibracao.md`
