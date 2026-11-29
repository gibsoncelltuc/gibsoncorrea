# Análise: "Fiz 10 Vídeos Virais no Claude em 10 minutos" (canal LABS, 11:49) + skill grátis
Fonte: descrição e capítulos do vídeo (o YouTube bloqueia assistir/baixar daqui) + a skill completa baixada do Google Doc da descrição, instalada em `.claude/skills/cartoon-audio-short/SKILL.md`.

## O que o vídeo ensina (pelos capítulos)
1. 00:00–01:12 — o estilo (2D chapado em mundo 3D) somou 200 milhões de views; por que viraliza.
2. 01:12–03:18 — achar referências virais e anotar movimentos de câmera e efeitos.
3. 03:18–03:26 — transformar as referências num PADRÃO (a skill).
4. 03:26–05:14 — roteiro que prende: gancho absurdo → cenário → escalada → virada → final irônico.
5. 05:14–06:35 — reproduzir o visual e criar a skill grátis para o Claude.
6. 06:35–07:52 — gerar o primeiro vídeo.
7. 07:52–10:28 — narração com IA (Voicebox grátis / ElevenLabs) e conectar o ElevenLabs ao Claude.
8. 10:28 — automatizar a produção.

## A receita da skill (o que importa)
- **Visual:** personagens 2D "cabeça de feijão" (cartões desenhados em canvas, contorno ameixa) num mundo 3D colorido com contorno de tinta preta, texturas pintadas, profundidade de campo e câmera deslizando. 1080×1920, 30 fps.
- **Ideias:** sempre 10 opções, com título de 5–8 palavras, gancho em forma de paradoxo ("Um homem vendeu a Torre Eiffel. Duas vezes."), virada, 2–3 grandes momentos visuais e um aviso de "verdade ou lenda".
- **Roteiro:** 3,7 palavras por segundo (20 s ≈ 75 palavras, 60 s ≈ 220). Ordem: gancho (sem introdução) → cenário em 1–2 frases → escalada de 2–4 batidas com 1 piada de exagero → "Mas quando…" → virada curta como últimas palavras. Números por extenso; nunca descrever o que já se vê.
- **Voz:** um narrador firme (ElevenLabs: voz grave, velocidade 1,05–1,1, estabilidade 45–55 %). A voz nunca é editada; a imagem é que se ajusta a ela, e cada reação cai 0–3 quadros antes da palavra.
- **Sem legenda** (a não ser que se peça).
- **Câmera:** deslizes suaves de 18–45 quadros, nada parado por mais de 4 quadros, rolagem de 3–5° no drama, tremor de 7 quadros no impacto. Corte seco só em salto de lugar ou tempo, com flash branco de 6 quadros. Planos: close no gancho → plano aberto de revelação → dois personagens → close no objeto → reação → movimento de ambiente no final.
- **Luz conta a história:** dia = normal, dourada = drama, azul-noite = explicação.
- **Virada:** música para, batida grave, empurrão de câmera com rolagem.
- **Personagens nunca congelam:** respiração, piscada, cabeça que acompanha as palavras fortes, antecipação → passa do ponto → assenta em mola.
- **Som:** música a 50 % (−6 dB) do volume da voz, efeitos a 50 % ou menos com pico limitado. Um só ganho linear mais limitador; nada de ducking.
- **Final:** −14 LUFS, pico −1 dBFS, H.264 CRF 17. Controle de qualidade de congelamento/preto e folha de contato antes do render longo.

## Comparação com a NOSSA ferramenta
A nossa `ferramenta-shorts/` usa **o mesmo motor** da skill: `web/main.js` com tinta e DOF, `roman.js`/`toon.js` (Pen API do mromidev), `motion.js`, `paint.js`, `timing.py` e `render.mjs`. O documento cita um `kit/` que não veio junto; não precisamos dele.

O que a skill tem e a gente ainda **não tem** (vale incorporar):
1. **`mix.py`**: trava música e efeitos em −6 dB da voz (RMS com gate) e limita os picos dos efeitos a 0,7× o pico da voz. Hoje a nossa mixagem não garante essa proporção.
2. **`finish.sh`**: ganho linear para −14 LUFS + limitador −1 dBFS + controle de qualidade de congelamento/preto.
3. **Regra das 10 ideias** com o aviso "verdade ou lenda" e verificação na internet.
4. **Roteiro mais curto**: o padrão deles é 20–30 s (o nosso é 60 s).
5. **Sem legenda por padrão** (a nossa ferramenta sempre põe legenda).

O que **nós já temos a mais**: folhas 1/2/3, catálogo de ações, auditor narração×tela, storyboard obrigatório, biblioteca 3D de animais e objetos, mapa real, modo de ação definitivo e o novo formato countryballs.

## Recomendação
Juntar os itens 1, 2 e 3 na ferramenta (são scripts pequenos, sem mexer no visual) e testar um vídeo de 25–30 s, sem legenda, com narração do ElevenLabs. É o formato que, segundo o vídeo, somou 200 milhões de views.
