# CRONOGRAMA - Curiosidades do Mundo EP 01 - A Sala Que Te Faz Pedir Demissão

Gerado em 03/12 12:03 | 10 cenas | metricas: acoes_encenadas 100%, acoes_chave_com_efeito 100%, explicacoes_cobertas 100%, cenario_e_epoca_ok 100%

## 1. Plano de cenas (o que cada frase vai mostrar)

Cena | Classe | Cenario | Camera | Quem | Multidao | Objetos | Efeito planejado | Frase
---|---|---|---|---|---|---|---|---
b0 | simples | interior escritorio | two | KEN, CHE | - | mesa_vazia | - | No Japão, tem empresa que paga você pra não fazer nada.
b1 | simples | interior escritorio | group | KEN, CHE | - | relogio_parede | - | E isso é um castigo, não um prêmio.
b2 | simples | interior escritorio | two | CHE, KEN | - | livro_lei | - | Lá, pra demitir, a empresa precisa cumprir quatro exigências da Justiç
b3 | simples | interior escritorio | group | CHE, KEN | - | mesa_vazia | - | O jeito é te mudar de setor, pra uma sala sem computador.
b4 | simples | interior escritorio | two | KEN | - | cadeira_escritorio, mesa_vazia, relogio_parede, Chair_1 | - | Só uma mesa vazia, uma cadeira e um relógio na parede.
b5 | simples | interior rua_toquio | two | KEN, COL | - | - | - | Os colegas param de falar com você até na rua.
b6 | chave | interior rua_toquio | close | KEN, CHE | - | - | corpo: tropa/personagens encenam a batalha; emissao: claroes de tiro, fumaca e poeira; luz: clarao; camera: 4 cameras em | O nome disso é oidashi-beya: sala de expulsão.
b7 | chave | interior rua_toquio | two | CHE, KEN | - | caixa_papelao | corpo: tropa/personagens encenam a batalha; emissao: claroes de tiro, fumaca e poeira; luz: clarao; camera: 4 cameras em | A empresa não te demite. Ela espera você pedir pra sair.
b8 | simples | interior tribunal | two | JUI, KEN | - | - | - | Um tribunal de Tóquio já chamou isso de pressão ilegal pra sair.
b9 | simples | interior escritorio | two | KEN, CHE | - | mesa_vazia | - | Por isso, ninguém comemora quando descobre que...

## 2. Etapas (em ordem; nenhuma comeca com a anterior pendente)

N | Etapa | O que confere | Estado | Proximo passo
---|---|---|---|---
1 | Roteiro e 4 folhas | folha 1 (roteiro), 2 (producao), 3 (acao) e 4 (pesquisa) geradas; triagem de cada frase | FEITO | 
2 | Pesquisa de campo | cada item do raio-X com referencia; quadro de prints olhado (13/12 itens) | FEITO | 
3 | Modelagem do que falta | todo objeto das cenas existe na biblioteca 3D, da epoca e no tamanho real | FEITO | 
4 | Travas do roteiro | folha 2 com 0 risco e folha 3 com 0 acao faltando (riscos agora: 0) | FEITO | 
5 | Voz | narracao neural gerada e tempos por palavra | FEITO | 
6 | Estilo e enquadramento | autoajuste de luz/cor e ajuste de camera de cada tomada | FEITO | 
7 | Gates | camera OK, todas as tomadas OK, estilo OK | FEITO | 
8 | Storyboard e grade de acoes | video inteiro em quadros + 1 quadro no instante de cada acao | FEITO | 
9 | Revisao escrita e aprovacao | uma linha por frase conferindo com a folha 3 e com o quadro da pesquisa | PENDENTE | ./aprovar_storyboard.sh salaexpulsao
10 | Render | todos os quadros renderizados nesta versao das folhas | REFAZER (a etapa anterior mudou) | 
11 | Montagem e som | trechos + voz + musica + efeitos; volume normalizado | REFAZER (a etapa anterior mudou) | 
12 | Conferencia | conferir.sh sem falha e folha de contato olhada | REFAZER (a etapa anterior mudou) | ./conferir.sh salaexpulsao
13 | Auditoria das acoes | 1 quadro do mp4 em cada palavra de acao | BLOQUEADO (etapa anterior pendente) | bash auditar_acoes.sh local salaexpulsao <mp4>
14 | Entrega | mp4 original 1080x1920 enviado; commit e push | BLOQUEADO (etapa anterior pendente) | 

**Etapa atual:** 9. Revisao escrita e aprovacao

