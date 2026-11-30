# LICOES VIVAS — cada correcao feita num video vira regra da ferramenta (ordem do Gibson 29/11)
Formato: data | video | defeito visto | regra automatica que impede de novo (arquivo)
- 29/11 | porco30 | "ninguem quis dar o primeiro tiro" mostrou um tiro | negacao vale ate a pontuacao (6 palavras) (mkvideo.py _neg_idx)
- 29/11 | porco30 | horta virou canteiro de rosas | horta/batata/legumes -> legumes (mk/Carrot) (mkvideo.py objetos)
- 29/11 | porco30 | "cinco navios" e so um no fundo | numero citado de navios/barcos/canhoes/tanques/avioes tem que aparecer (props ou "contagem_cenario") (mkvideo.py _riscos)
- 29/11 | porco30 | Carrot.gltf sem .glb derrubou o render | modelo inexistente vira RISCO na folha 2 antes do render; carregador aceita megakit/*.gltf (mkvideo.py _riscos, web/core.js)
- 29/11 | porco30 | predio de tijolos e celeiro genericos na fazenda de 1859 | cenario exclusivo v_* nao recebe objetos de lugar genericos (mkvideo.py LUGARES)
- 29/11 | porco30 | cavalaria na praia sem cavalo na historia | cavalaria automatica so se a narracao citar cavalo, em cenario exclusivo (mkvideo.py cavalaria)
- 29/11 | porco30 | "os ingleses ameacaram" sem ingles na cena | grupo sujeito da acao tem que estar em who/crowd ("grupos" no beats.json) (mkvideo.py _riscos)
- 29/11 | porco30 | fonte "American Camp" era de Bangladesh | artigo que nao cita as palavras-chave do tema e descartado ("pesquisa.chaves") (pesquisa_historica.py)
- 29/11 | porco30 | imagens fora do tema no quadro (sikhs, mapa de banheiro) | quadro so passa com moodboard_revisado.txt; prints_ruins.txt nunca volta (verificar_pesquisa.py, pesquisa_historica.py)
- 29/11 | porco30 | pradaria verde, mas a foto de verao e dourada | folha 4 "Ambientacao" exige a paleta em hex tirada das fotos (verificar_pesquisa.py)
- 29/11 | porco30 | Wikipedia recusou pedidos seguidos | espera crescente e nova tentativa (pesquisa_historica.py)
- 29/11 | countryball | 10 quadros parados seguidos | camera com deriva proporcional; finish.sh reprova > 4 quadros parados (cb.js, finish.sh)
- 29/11 | mixagem | efeitos medidos errado (-5,4 dB) | gate relativo para musica/efeitos (mix.py)
Regras gerais do dia: pesquisa historica com fontes e cenario EXCLUSIVO por video travam o render (verificar_pesquisa.py, chamado pelo make_video.sh).
- 29/11 | porco30 | auditor dizia que a baia exclusiva nao tinha mar e chamava o cenario principal de 'street' | auditor le o cenario principal do beats.json e aceita "cenarios_com_agua" (auditar_narracao.py)
- 29/11 | porco30 | MP4 final saiu sem acabamento | todo video passa pelo finish.sh no fim do make_video (-14 LUFS, QA); Gibson: qualidade top, video pode ter ate 200 MB (CRF 14, -tune animation, AAC 320k) (make_video.sh, finish.sh)
- 29/11 | todos | pisca-pisca e boca abrindo sozinha | rosto troca so quando a narracao pede (sem ciclo por relogio), piscar natural por personalidade (35-200 quadros), boca so na fala entre aspas com visemas silaba a silaba (acting.js)
- 29/11 | todos | personagens iguais | PERSONALIDADE por figurino ("personalidades" no beats.json ou sorteio fixo): rosto de repouso e reacao propria; +10 expressoes (duvida, espanto, pavor, furia, nojo, vergonha, orgulho, pensativo, esperanca, malicia) e nomes em portugues (toonbase.js, acting.js)
- 29/11 | rostos | estudo de repositorios publicos (Rhubarb Lip Sync, three-vrm, Inochi2D) | boca com os 9 formatos Hanna-Barbera/Rhubarb (A-H, X) por letra, com intermediarios; canais separados (emocao de olho fechado anula a piscada); sobrancelha mistura a emocao anterior com a nova em 4 quadros; microajuste de olhar no repouso (acting.js, toonbase.js)
- 29/11 | porco30 | erro "_sac" (variavel usada antes de criar) derrubou o gate | antes de relancar o video, renderizar quadros de teste do motor alterado (render.mjs) -- passo obrigatorio apos mexer em web/
- 29/11 | porco30 | na fala "Cem dolares!" a camera mostrava o fazendeiro e o dono falava cortado | roteiro marca quem fala ("fala": "IRL"): ele vai em 1o no enquadramento e e quem mexe a boca; fala entre aspas sem "fala" gera AVISO (mkvideo.py, acting.js)

## 29/11 - Versao em ingles (canal e em ingles)
- Erro: o motor de acao so entende verbos em portugues; na versao EN o tiro no porco, "cobrou", "ameacaram" etc. sumiam (17 acoes em vez de 31).
- Correcao na ferramenta: beats.json com `"idioma": "en"` exige em cada cena `"lexico"` = glosa em portugues com o MESMO numero de palavras e o verbo na mesma posicao (o tiro cai no instante de "shot"). Voz e legenda usam "say" (ingles); mkvideo, auditar_narracao e verificar_modo_acao leem a glosa. `"versao_de": "<id>"` reaproveita pesquisa e cenarios exclusivos do original (mesmo video, outro idioma - nao conta como cenario repetido).
- "grupos" deve ter os nomes nos dois idiomas; frase de negacao ("nobody wanted to fire") leva `"tiros": false`.

## 29/11 - Dinheiro cortado na mao (porco) + fisica
- Erro: cada personagem e' desenhado numa CARTA de tamanho fixo (600x1000); mao esticada com dinheiro, arma erguida, chapeu alto e o rabo do porco passavam da borda e eram CORTADOS (226 quadros no porco EN).
- Correcao na ferramenta: carta com folga (240 de cada lado, 150 no topo; personagem do mesmo tamanho) em web/tail.js. `edgecheck.mjs` mede no video inteiro: desenho encostado na borda da carta, pe enterrado, personagem flutuando e personagem DENTRO/atravessando objeto (barraca, casa). Roda sozinho no make_video antes do storyboard e TRAVA se achar algo (logs/fisica_<id>.txt).
- Ja achou: soldado AME atravessando barraca no porco (15,3-17,1 s). Correcao: mudar caminho/posicao/plano da cena.

## 29/11 - Clima 2 e particulas
- Novo no motor (web/weather.js): chuvisco, granizo (quica no chao), respingos da chuva, RAIOS com clarao, TERREMOTO (camera treme), INUNDACAO (agua sobe nas canelas), BRASAS subindo, CINZAS caindo, POEIRA/areia, FUMACA de batalha, GRAO de filme.
- Roteiro: "clima": chuvisco|chuva|tempestade|granizo|neve|nevasca|neblina|vento|poeira|terremoto|inundacao|incendio|batalha (ou palavras da narracao). "grao": 0.5 (filme antigo). "particulas": {"embers":1,...} ajuste fino ou false. Cena de batalha ganha brasas/cinza/fumaca sozinha.
- Sons sintetizados (audio_story.py): rainfx, windfx, thunder (4 quadros depois do clarao, mesmo relogio do motor), hailfx, quakefx, waterfx, firefx.
- Particula sem textura sai QUADRADA: sempre map redondo. Particula espalhada pelo cenario some no plano aberto: colocar dentro do quadro (2-16 m na frente da camera).

## 29/11 - Batalhao de verdade, poeira de marcha e fisica da tropa (ordem do Gibson)
- Batalha em plano aberto = 60 soldados de CADA lado (ate 100 com "batalhao": 100), cada um com saida, velocidade, expressao, semente e quedas proprias. Tropa citada na narracao (batalhao/exercito/tropa/soldados/homens) = 50+ na multidao.
- Poeira de marcha no motor (weather.js marchDust): quem anda/corre levanta poeira nos pes, na cor do chao ("poeira_cor": {"<cenario>": "#hex"}; neve e chuva automaticas).
- "lados": ["BRI", "GER"] no beat manda; antes o motor pegava os 2 primeiros exercitos da lista e pos ALIADOS se enfrentando.
- "campo": {"<cenario>": [z_frente, z_fundo]} = faixa de chao livre; tropa e multidao se arrumam dentro dela (mais colunas, menos fundo) e nao atravessam parapeito, tanque, cratera, cruz.
- edgecheck (fisica): pulo de comemoracao nao conta como flutuar; motorista dentro do carro nao conta como "dentro de objeto".

## 29/11 - Bugs da ferramenta achados no EP 1 (todos corrigidos)
- Serie em ingles ("Wars in 60 Seconds") nao era reconhecida como guerra: soldados viravam "personagem unico" e a tropa era completada com CIVIS de chapeu de palha. Agora: qualquer roteiro com soldado armado = guerra.
- "comecou a guerra" na frase de abertura criava batalha automatica dentro do carro: "batalha": false no beat agora e' respeitado.
- Sequencia de acao + camera de veiculo gerava JS quebrado (dois embrulhos): corrigido (_seq_ok).
- Comentario no meio da linha do mkvideo ANULAVA "mover" e "carregado" dos objetos: aviao, navio e objeto na mao nao se mexiam. Corrigido.
- Figurino com true em campo de cor (dress, moustache...) quebrava o desenho: vira cor padrao.
- Frase metaforica ("Europa em chamas") punha fogo de verdade: use "fogo": false + "riscos_ok".
- Camera do veiculo: "dist", "cam_dx", "cam_dz" (mira deslocada para caber carro + quem esta ao lado no quadro vertical); "slots": [x] fixa onde o personagem fica; "nocut": true sem sub-corte.
- Objeto que se move (aviao): o motor vira o objeto na direcao do movimento com a FRENTE em +Z; modele com o nariz em +Z.
- Imagens da Wikimedia: politica de robos recusa download sem contato no User-Agent. A pesquisa segue com os textos e a paleta (nao burlar).

## 29/11 - Grao de filme pesa no arquivo (EP 1)
- "grao" 0.25 em video de 60 s deu 326 MB em CRF 14 (ruido pixel a pixel nao comprime); o acabamento desceu sozinho ate CRF 18 (182 MB).
- Regra: "grao" no maximo 0.1 (ou nenhum) em video de 60 s; reservar grao forte so para cena curta de "filme antigo".

## 29-30/11 - Efeitos "Hollywood" (ordem do Gibson) - web/fx2.js
- FOGO VIVO: qualquer prop com "fire" no nome ganha labaredas em camadas (tremem e mudam de altura), linguas subindo, fumaca, e LUZ alaranjada piscando que ilumina o cenario.
- EXPLOSAO 3D: "burst" com s >= 1.5 vira bola de fogo (branco-amarelo -> laranja -> fumaca), onda de choque, destrocos com gravidade, coluna de fumaca e clarao de luz real. Tiro (s < 1.5 ou "flash") = so clarao de luz curto.
- VEICULOS: no chao levantam poeira e soltam fumaca de escapamento; aviao inclina nas curvas e tem disco de helice; rodas/helice como PECAS SEPARADAS ("wheel...", "propeller") giram no motor -- formas.py peca('nome') e save() dos v_*.py.
- AVIAO ATACANDO: props com {"bombas": true} soltam bombas que caem com gravidade e explodem no chao; {"tiros": true} disparam tracantes do nariz com clarao.
- Luzes: 6 PointLight fixas (sem recompilar shader) acendem nos efeitos mais fortes perto da camera. Luz de fogo forte demais deixa a cena toda laranja (intensidade ~5, alcance 6-9 m).
## 29/11 - Erros achados (corrigidos na ferramenta)
- Sofia apareceu ATIRANDO com fuzil no EP 1 (o gesto "atira" ia para o 1o da cena). Agora a arma vai para "atirador" ou para quem tem fuzil; civil sem arma nunca atira.
- "desembarcaram" punha navio generico da biblioteca no meio da tropa: "desembarque": false respeitado e cenario exclusivo nunca recebe navio generico.
- Coluna de tanques atravessada na estrada (girada 90 graus): modelo com o comprimento em X -> ry 0 para andar ao longo da estrada.
- Objeto dividido em pecas: a malha precisa do prefixo 'red_' para passar na checagem de objeto liso.

## 30/11 - Video grande demais para baixar no celular
- EP 2 com 166 MB (master CRF 16) nao baixava no app do Gibson; o porco com 55 MB baixava. Agora todo video tem o MASTER (qualidade maxima, fica aqui) e a VERSAO DE ENTREGA (./entrega.sh <id>: 2 passadas a 6,4 Mbps, ~50 MB/min, igual a vista). Entregar sempre a de out/entrega/.
- 30/11 (EP4 euairan): o MARCO automatico (mesquita por citar Teera/Ira) entrava em TODO cenario exclusivo, ate no mar e na sala de paz. Agora cenario v_ nao recebe marco generico (o marco pesquisado ja esta no SETDEF). Cena de ataque (Soleimani, Bagda 2020): carros do comboio queimados modelados no Blender (objetos_euairan2.py) + fogo + brasas.
- 30/11: fogo = so o fogo VIVO do fx2 (labaredas, fumaca, brasas, luz); o modelo kit/fire (cone parado) fica invisivel. Coluna de veiculos parada no cenario: longe da faixa da tropa (EP3: cano do T-72 atravessava soldados marchando) -> estrada em 2 faixas, parados atras, andando na frente.
- 30/11: som de duracao (steps/sea/gulls/birds) vindo de palavra de acao saia sem o fim -> mixagem quebrava DEPOIS do render (EP4). Corrigido em mkvideo (KWSFX).
- 30/11 (Gibson): motorista do carro de 1914 afundado nas ferragens e no banco de tras. Agora "veiculo" aceita mot_dx/mot_y/mot_dz (posicao do motorista por modelo); carro do arquiduque: mot_dx 0.42, mot_y 0.08 (banco da frente, atras do volante). Conferir o motorista em quadro de teste antes do render.
- 30/11: profissao 'mineiro' nao existia na tabela -> figurino vazio gerava ', ,' e o story.js quebrava (GATE FALHOU em 3 s). Adicionado + guarda para corpo vazio.
- 30/11: 'hora: noite' VALE ATE OUTRA CENA MUDAR (a noite se espalha). Video com noite no meio: marque 'hora' em TODAS as cenas (dia/pordosol/noite). 'light' nao desfaz a noite herdada.
- 30/11: pulo com gravidade (y em funcao) agora conta como pulo na fisica (antes 'flutuando').
- 30/11: placa no 1o beat (WHAT IF) gera 'detalhe' na placa: a camera desce e corta a cabeca do personagem. Use "detalhe": false no beat da placa.
- 30/11: cenario fechado (caverna/sala com teto) + grande momento (plano aberto que recua d=34, el=30): a camera sai pelo teto. Cenario de grande momento sem teto.
- 30/11: 'firme' (adjetivo) criava kit/borracha na frente do personagem (Lua b6). Removido de ENC_RES.
