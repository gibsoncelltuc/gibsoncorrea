#!/usr/bin/env python3
"""Gera um arquivo .rbxlx por jogo, pronto para abrir no Roblox Studio com dois cliques (sem Rojo).
Uso: python3 gerar_arquivos_studio.py  ->  abrir_no_studio/*.rbxlx
"""
import os, re, glob
from xml.sax.saxutils import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, 'abrir_no_studio')
n = [0]


def item(classe, nome, filhos='', fonte=None, extra=''):
    n[0] += 1
    props = f'<string name="Name">{escape(nome)}</string>' + extra
    if fonte is not None:
        assert ']]>' not in fonte
        props += f'<ProtectedString name="Source"><![CDATA[{fonte}]]></ProtectedString>'
    return f'<Item class="{classe}" referent="RBX{n[0]}"><Properties>{props}</Properties>{filhos}</Item>'


def scripts(pasta, troca=None):
    out = ''
    for f in sorted(glob.glob(os.path.join(pasta, '*'))):
        base = os.path.basename(f)
        if os.path.isdir(f):
            out += item('Folder', base, scripts(f, troca))
            continue
        src = open(f, encoding='utf-8').read()
        if troca and base == 'Config.luau':
            src = re.sub(r'local JOGO = "[^"]*"', f'local JOGO = "{troca}"', src)
        if base.endswith('.server.luau'):
            out += item('Script', base[:-12], fonte=src)
        elif base.endswith('.client.luau'):
            out += item('LocalScript', base[:-12], fonte=src)
        elif base.endswith('.luau'):
            out += item('ModuleScript', base[:-5], fonte=src)
    return out


def montar(projeto, arquivo, troca=None):
    src = os.path.join(AQUI, projeto, 'src')
    corpo = ''
    if os.path.isdir(os.path.join(src, 'shared')):
        corpo += item('ReplicatedStorage', 'ReplicatedStorage', item('Folder', 'Shared', scripts(os.path.join(src, 'shared'), troca)))
    corpo += item('Lighting', 'Lighting', extra='<token name="Technology">4</token>')  # luz Future (acabamento de cinema)
    corpo += item('ServerScriptService', 'ServerScriptService', item('Folder', 'Server', scripts(os.path.join(src, 'server'))))
    corpo += item('StarterPlayer', 'StarterPlayer', item('StarterPlayerScripts', 'StarterPlayerScripts', item('Folder', 'Client', scripts(os.path.join(src, 'client')))))
    xml = '<roblox xmlns:xmime="http://www.w3.org/2005/05/xmlmime" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:noNamespaceSchemaLocation="http://www.roblox.com/roblox.xsd" version="4">' + corpo + '</roblox>\n'
    os.makedirs(SAIDA, exist_ok=True)
    open(os.path.join(SAIDA, arquivo), 'w', encoding='utf-8').write(xml)
    print(arquivo, len(xml) // 1024, 'KB')


JOGOS = [('motor', '01_Raise_an_Alpha.rbxlx', 'CrieUmBicho'), ('motor', '02_Catch_the_Kraken.rbxlx', 'Pescaria'),
         ('motor', '03_Mais1_Aura_Legends.rbxlx', 'MaisUmAnime'), ('motor', '04_Rei_do_Bairro.rbxlx', 'Mercadinho'),
         ('ragdoll', '05_Flop_Fighters.rbxlx', None), ('sobrevivencia', '06_Cub_to_King.rbxlx', None),
         ('terror', '07_Noites_das_Lendas.rbxlx', None), ('roubo', '08_Roubo_Selvagem.rbxlx', None), ('lendas', '09_Pequenas_Lendas.rbxlx', None),
         ('borrao', '10_Estudio_Borrao.rbxlx', None)]
if __name__ == '__main__':
    for p, a, t in JOGOS:
        montar(p, a, t)
