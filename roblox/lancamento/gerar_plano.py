# Gera PLANO_LANCAMENTO_19_JOGOS.md e um textos.md em cada pasta de jogo (título, descrição, palavras-chave, imagens).
# Uso: python3 gerar_plano.py   (rode de novo sempre que mudar dados_lancamento.py)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dados_lancamento import JOGOS, titulo, descricao
AQUI = os.path.dirname(os.path.abspath(__file__))

# passes sugeridos por gênero (nome, preço normal em Robux); na semana de estreia o preço é a metade
PASSES = {
    'Simulação': [('Moedas 2x', 199), ('Sorte 2x', 249), ('VIP', 399), ('Auto-coletar', 149)],
    'Luta': [('VIP', 299), ('Efeitos de golpe', 149), ('Dano 2x no treino', 199)],
    'Sobrevivência': [('Lanterna forte', 149), ('Vida extra', 99), ('VIP', 249)],
    'Roleplay': [('Casa grande', 249), ('Carros especiais', 199), ('VIP', 299)],
    'RPG': [('Inventário maior', 149), ('Experiência 2x', 249), ('VIP', 349)],
    'Estratégia': [('Torres premium', 249), ('Velocidade 2x', 149), ('VIP', 299)],
    'Tiro': [('Visuais da arma', 199), ('Efeitos de vitória', 149), ('VIP', 299)],
    'Esporte': [('Kart turbo visual', 199), ('Pinturas', 149), ('VIP', 249)],
}
def passes(j):
    for k, v in PASSES.items():
        if j['genero'].startswith(k): return v
    return PASSES['Simulação']

def textos(j):
    L = [f"# {j['n']:02d}. {j['pt']} / {j['en']}", '',
         f"**Gênero no Roblox:** {j['genero']}", f"**Palavras-chave (use no título, na descrição e nas tags):** {j['kw']}", '',
         '## Título (máx. 50 caracteres)',
         f"- Inglês (idioma principal): `{titulo(j, 'en')}` ({len(titulo(j, 'en'))} caracteres)",
         f"- Português (tradução, em Localização): `{titulo(j, 'pt')}` ({len(titulo(j, 'pt'))} caracteres)",
         '- Depois da semana de estreia: tire o `[🔥LAUNCH]` / `[🔥LANÇAMENTO]` e troque por `[UPDATE]` quando sair atualização.', '',
         f"## Descrição em inglês ({len(descricao(j, 'en'))} de 1000 caracteres)", '```', descricao(j, 'en'), '```', '',
         f"## Descrição em português ({len(descricao(j, 'pt'))} de 1000 caracteres)", '```', descricao(j, 'pt'), '```', '',
         '## Imagens desta pasta (subir no Creator Hub)',
         '- **Ícone:** `icone_EN.png` no inglês e `icone_PT.png` na tradução em português (512x512, com a faixa -50%). Depois da semana: `icone_normal_EN.png` / `icone_normal_PT.png`.',
         '- **Miniaturas (thumbnails), nesta ordem:** 1º `capa1_promo_EN.jpg` (com o selo Black Friday), 2º `capa2_EN.jpg`. Na tradução em português: `capa1_promo_PT.jpg` e `capa2_PT.jpg`.',
         '- Acrescente 2 ou 3 prints do jogo de verdade (1920x1080) assim que o jogo estiver pronto. O Roblox aceita até 10.',
         '- Depois da semana de estreia: troque o ícone pelo `icone_normal` e apague a `capa1_promo`, deixando a `capa2` como primeira.', '',
         '## Passes (preço normal → preço da semana de estreia)']
    for nome, p in passes(j):
        L.append(f"- {nome}: {p} → **{round(p / 10) * 5} Robux** (-50%)")
    L += ['', 'Sem caixa, ovo ou roleta paga: só venda direta (regra da LOJA.md e lei brasileira de 2025 sobre jogos para menores).']
    return '\n'.join(L) + '\n'

PLANO = """# Plano de lançamento: 19 jogos, Black Friday de lançamento

Feito em 03/12/2026. Os textos e imagens de cada jogo estão em `lancamento/<nº>_<Nome>/` (arquivo `textos.md` + capas + ícones).
Para mudar um texto: edite `dados_lancamento.py` e rode `python3 gerar_plano.py` e `python3 montar_capas.py`.

## 1. A promoção (igual nos 19 jogos)
- **Nome:** "Black Friday de Lançamento" (em inglês: "Launch Black Friday").
- **Duração:** 7 dias a partir do dia em que o jogo ficar público. Marque a data de fim e **cumpra**: no 8º dia o preço volta ao normal.
- **O que tem:**
  1. **-50% em todos os passes.** Você muda o preço de cada passe no Creator Hub no dia 1 e volta no dia 8 (a tabela de preços está no `textos.md` de cada jogo).
  2. **2x recompensas** (moedas, experiência) durante a semana. No código: um multiplicador `EVENTO_2X = true` com data de fim.
  3. **Código LAUNCH / LANCAMENTO:** dá um presente grátis (moedas ou um item visual).
  4. **Selo de fundador:** quem jogar na semana de estreia ganha um título ou insígnia "Fundador" que nunca mais volta. É o que faz o jogador voltar e contar para os amigos.
- **Dentro do jogo:** placa na entrada e botão na loja com o preço antigo riscado, o preço novo e uma contagem regressiva até o fim.
- **Honestidade de preço:** o preço "de" tem que ser o preço real que o passe terá depois da semana. Nunca suba o preço antes para fingir desconto.
- **Nada de sorte paga:** caixas, ovos e roletas só com moeda ganha jogando. Tudo o que custa Robux é venda direta.
- **Nada de recompensa por curtida:** não prometa código ou item em troca de curtir/favoritar (o Roblox pune isso na descoberta). Pedir curtida pode; pagar por ela, não.

## 2. Ordem para publicar cada jogo (Creator Hub, create.roblox.com)
1. **Teste privado:** jogo em "Privado", jogue com 2 ou 3 contas e confira loja, passes, códigos e salvamento.
2. **Informações básicas:** nome (título do `textos.md` em inglês), descrição em inglês, gênero e subgênero (estão no `textos.md`).
3. **Localização:** em "Localização", ative o português, cole o título e a descrição em PT e suba o ícone e as capas em PT.
4. **Ícone e miniaturas:** suba os arquivos da pasta na ordem do `textos.md`.
5. **Questionário de maturidade:** responda com sinceridade (os nossos são todos de classificação baixa; o Estúdio Borrão tem susto leve, marque "medo leve").
6. **Passes e produtos:** crie cada passe com o preço da semana de estreia e coloque o ID de cada um no código do jogo (`Loja`/`LOJA.md`).
7. **Dispositivos:** marque celular, tablet, computador e console (a maioria dos jogadores joga no celular).
8. **Público:** mude para "Público" e copie o link.

## 3. Lançar os 19 juntos: o que dá certo e o que não dá
- **Dá certo publicar todos no mesmo dia:** os jogos aparecem para quem procura pela palavra do gênero e cada um ganha sua chance.
- **O que não dá:** dividir o dinheiro de anúncio igual entre 19. O Roblox só empurra (algoritmo de descoberta) o jogo que segura jogador: tempo de sessão, volta no dia seguinte e jogadores ao mesmo tempo.
- **Plano:**
  1. **Dias 1 a 3:** todos públicos, sem anúncio. Olhe no painel de Análises de cada jogo: tempo médio de sessão e retenção do dia 1.
  2. **Dia 4:** escolha os **3 ou 4 melhores** pelos números e coloque o dinheiro de anúncio só neles.
  3. **Dia 8:** a promoção acaba; quem ficou bom ganha a primeira atualização. Quem ficou fraco: troque ícone e capa (teste A/B de miniatura no Creator Hub) antes de gastar mais.
- **Nossa aposta inicial (antes dos números):** Esteira dos Esquisitos (gênero "roubar", o que mais cresce), Mina dos Bichinhos (simulação, o maior gênero), Estúdio Borrão (terror com visual diferente) e Crie um Alfa (jogo mais pronto).

## 4. Anúncios (Roblox Ads Manager, ads.roblox.com)
- **Formato:** anúncio patrocinado do jogo (aparece na página inicial e na busca). Use a `capa1_promo` como imagem.
- **Verba:** comece pequeno por jogo (por exemplo 5.000 a 10.000 Robux por dia nos 3 ou 4 escolhidos) e só aumente no jogo em que o custo por jogador cair.
- **Público:** idade 9+ e todos os países de língua inglesa e portuguesa; deixe o Roblox otimizar por "visitas".
- **Fora do Roblox:** os vídeos de prévia viram reels/shorts com o link do jogo (TikTok, YouTube Shorts, Instagram). Um por dia, girando os jogos.

## 5. Grupo e comunidade
- Crie **um grupo único** (por exemplo "Estúdio Gibson") e publique os 19 jogos nele: quem entra no grupo por um jogo vê os outros 18.
- Recompensa por entrar no grupo pode (um item visual); a descrição de cada jogo já convida.
- Um servidor de Discord ou canal do WhatsApp para avisar códigos novos e atualizações.

## 6. Calendário sugerido
| Dia | O que fazer |
|---|---|
| -3 a -1 | Teste privado de todos, passes criados, imagens e textos subidos |
| 0 | Todos públicos, promoção ligada, primeiro reel |
| 1 a 3 | Olhar Análises, responder comentários, corrigir erros |
| 4 | Anúncio só nos 3 ou 4 melhores |
| 7 | Último dia: aviso "acaba hoje" no jogo e nos reels |
| 8 | Preço normal, tirar o selo das capas e o `[LAUNCH]` dos títulos |
| 14 | Primeira atualização nos melhores, com título `[UPDATE]` |

## 7. Os 19 jogos
| Nº | Nome em inglês | Nome em português | Gênero | Pasta |
|---|---|---|---|---|
"""

def main():
    linhas = []
    for j in JOGOS:
        pasta = os.path.join(AQUI, j['pasta']); os.makedirs(pasta, exist_ok=True)
        open(os.path.join(pasta, 'textos.md'), 'w').write(textos(j))
        linhas.append(f"| {j['n']} | {j['en']} | {j['pt']} | {j['genero']} | `{j['pasta']}/` |")
        for L in ('pt', 'en'):
            assert len(titulo(j, L)) <= 50 and len(descricao(j, L)) <= 1000, (j['id'], L)
    open(os.path.join(AQUI, 'PLANO_LANCAMENTO_19_JOGOS.md'), 'w').write(PLANO + '\n'.join(linhas) + '\n\n'
        '> Os jogos 1 a 9 são os que já existem neste projeto. Se os 9 que estão no computador da empresa forem outros, '
        'basta pôr os nomes e as imagens no `dados_lancamento.py` e rodar os dois scripts de novo.\n')
    print('ok', len(JOGOS), 'jogos')

if __name__ == '__main__':
    main()
