# ferramenta-shorts v13: o que o vídeo LABS ensina aplicado à nossa ferramenta (29/11)

## 1. Diagnóstico de gaps (v12 → o que faltava)
| Técnica do vídeo | v12 | v13 (feito e testado) |
|---|---|---|
| Medir a referência em números (folha de 60 quadros, câmera, cor) | não tinha | `analise_ref.py` → folha60.jpg, camera.csv, style_profile.json |
| Câmera nunca parada | o motor principal já cumpria (0 quadros parados); o countryball tinha sequências de 10 quadros | trava no QA (máx. 4 quadros) + countryball corrigido (0) |
| Fórmula de roteiro (gancho → ano/lugar → escalada → virada → fechamento, 86 palavras/30 s) | o roteiro antigo do porco reprovava (sem ano no começo, 62 s) | `roteiro_formula.py` com motivo e correção |
| Música e efeitos a 50 % da voz, −14 LUFS | mixagem manual | `mix.py` (−6,0 dB medido) + `finish.sh` (−14 LUFS, −1 dBFS) |
| QA final (congelado, preto, tamanho) | parcial | `finish.sh` reprova congelamento, preto, > 4 quadros parados e > 30 MB (ajusta o CRF sozinho) |
| Pacote < 30 MB | não tinha | `empacotar.sh` (partes de 4,4 + 29,0 + 0,5 MB) |
| Skill para não reensinar | parcial (MANUAL) | `.claude/skills/shorts-2d-em-3d/` + `cartoon-audio-short` (original do vídeo) |
| Sombra do personagem no chão, luz quente, contorno | o motor principal já faz (three.js: sombra por shadow map, tinta, DOF) | medido: luz "quente", saturação 0,50 |

## 2. Blueprint da skill (instalada em `.claude/skills/shorts-2d-em-3d/`)
- `SKILL.md`: regras fixas e o fluxo de 8 etapas, cada uma com o teste que a libera.
- `ref/roteiro.md`: a fórmula de retenção e as densidades.
- `ref/direcao_arte.md`: os alvos em números (câmera, luz, cor, personagem 2D, cortes).
- `ref/qa.md`: tabela etapa → comando → critério de aprovação.
- `ref/calibracao.md`: o protocolo dos 3 episódios e quando congelar (`/skill-creator`).

## 3. Roadmap
**Prioridade 1 (feito nesta rodada):** `analise_ref.py`, `roteiro_formula.py`, `mix.py`, `finish.sh`, `empacotar.sh`, `teste_v13.sh` (10/10), anti-slide no countryball e a skill.

**Prioridade 2 (estrutural, a decidir):**
- **Render no Blender (EEVEE) em vez do three.js.** Testado aqui: funciona, o personagem 2D projeta sombra real, mas leva 13 s por quadro (22 s com contorno Freestyle). Um vídeo de 30 s levaria cerca de 3 h; o three.js leva cerca de 15 min. A alternativa híbrida (o Blender constrói todo o 3D e exporta GLB, e o three.js renderiza) é o que já usamos.
- **`style_profile.json` → presets de luz e câmera** automáticos no `mkvideo.py`.
- **Narração local:** o Voicebox exige o modelo no Hugging Face (o host está liberado). Hoje usamos edge-tts (voz Antonio pt-BR) ou o upload da voz do Gibson. O ElevenLabs precisa do conector na conta do Gibson.
- **Alinhamento por palavra:** o `timing.py` já faz frase a frase; o faster-whisper funciona aqui para chegar ao nível de palavra.

## 4. Plano de teste dos 3 vídeos
1. **Piloto: Guerra do Porco, 30 s.**
   - O roteiro passa no `roteiro_formula.py`.
   - O storyboard é aprovado.
   - O `finish.sh` dá QA OK.
   - O `analise_ref.py` fica dentro dos alvos.
   - O Gibson aprova.
2. **Dois episódios seguintes** (ex.: Guerra do Balde, Guerra do Bolo) com a mesma skill e sem correção manual.
3. **Congelamento.** Anotar os desvios em `CALIBRACAO.md`, transformar em regra e congelar quando os 3 passarem.
