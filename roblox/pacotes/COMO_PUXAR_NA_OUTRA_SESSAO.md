# Como puxar tudo desta sessão em outra sessão do Claude Code

- **Repositório:** `gibsoncelltuc/gibsoncorrea` (https://github.com/gibsoncelltuc/gibsoncorrea)
- **Branch:** `claude/great-hamilton-oq9k0b`
- **Pasta:** `roblox/`

## O que está nesta pasta (`roblox/pacotes/`)
- `CONVERSA_COMPLETA.md`: a conversa inteira em texto (mensagens do Gibson e respostas do Claude).
- `skill/skill_roblox_jogos_parte1.zip` até `parte5.zip`: a skill universal completa. Descompacte as 5 na mesma pasta.
- `jogos/<Nome>.zip`: um por jogo, com prévia (mp4), documento, estudo do top 10 e script do Blender.
- O lançamento dos 19 jogos (capas, ícones, textos e plano) já está aberto em `roblox/lancamento/`.

## Mensagem para colar na outra sessão
> Puxe o trabalho do branch `claude/great-hamilton-oq9k0b` do repositório `gibsoncelltuc/gibsoncorrea`:
> `git fetch origin claude/great-hamilton-oq9k0b && git checkout claude/great-hamilton-oq9k0b`
> (se der conflito com o que está aberto, use `git checkout -b trabalho_roblox origin/claude/great-hamilton-oq9k0b`).
> Depois:
> 1. leia `roblox/RETOMAR.md` inteiro e `roblox/pacotes/CONVERSA_COMPLETA.md`;
> 2. instale a skill: `cd roblox/pacotes/skill && for p in skill_roblox_jogos_parte*.zip; do unzip -o -q $p -d ../../../.claude/skills/; done`;
> 3. abra os jogos: `cd ../jogos && for z in *.zip; do unzip -o -q $z -d ../../jogos_abertos/; done`;
> 4. use a skill `skill_roblox_jogos` e o `<Nome>_DOCUMENTO.md` do jogo para montar o jogo no Roblox Studio.
>    O primeiro sugerido é Esteira dos Esquisitos.
>    Os modelos 3D saem do Blender com os scripts de `previa_blender/` e `blender/`.

## Para o Claude mexer direto no Roblox Studio
A sessão precisa ser **local**, no seu computador, onde o Studio está instalado. Uma sessão na nuvem não alcança o Studio.
1. No Studio, abra Assistant > "..." > Manage MCP Servers.
2. Ligue "Enable Studio as MCP server".
3. Em Quick connect, ligue Claude Code.
4. Reinicie o Claude Code na pasta do repositório e cole a mensagem acima.

## Sem Git no computador
Baixe tudo pelo navegador: no GitHub, abra o repositório, troque o branch para `claude/great-hamilton-oq9k0b`, depois clique em Code > Download ZIP.
