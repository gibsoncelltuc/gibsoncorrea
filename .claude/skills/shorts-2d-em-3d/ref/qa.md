# QA (cada item trava a entrega)
| etapa | comando | aprova quando |
|---|---|---|
| roteiro | roteiro_formula.py | ROTEIRO OK |
| folhas | verificar_folhas.py / verificar_modo_acao.py / auditar_narracao.py | 0 falha |
| storyboard | olhar storyboard.jpg + aprovar_storyboard.sh | revisao escrita por cena |
| som | mix.py | musica -6,0 dB e efeitos <= -6 dB vs voz |
| final | finish.sh | QA OK: 0 congelamento, 0 preto, <= 4 quadros parados, -14 LUFS, video ate 200 MB em qualidade maxima |
| estilo | analise_ref.py | perfil dentro dos alvos de direcao_arte.md |
| pacote | empacotar.sh | todas as partes < 30 MB |
