"""TRAVAS DO GIBSON (29/11): (1) pesquisa historica com fontes; (2) cenario INEDITO e EXCLUSIVO por video.
uso: python3 verificar_pesquisa.py <id>   -> codigo 1 (bloqueia o render) se:
 - referencias/<id>/folha4_pesquisa.md nao existe, ou alguma das 8 secoes (geografia, cenarios, ambientacao, vestimentas, objetos, veiculos,
   animais, utensilios) esta vazia ou sem citacao [n] de fonte; menos de 3 fontes de texto baixadas; sem moodboard
 - alguma cena usa cenario generico da biblioteca (countryside, harbor, mountain...) em vez de um cenario exclusivo "v_<id>_*"
 - o cenario exclusivo (arquivo web/sets/v_<id>.js) nao existe, ou reaproveita nome/arquivo de cenario de outro video"""
import json, os, re, sys, glob
ID = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__))); ERR = []
# TRADUCAO (29/11): "versao_de": "<id original>" = o MESMO video em outro idioma -> usa a pesquisa e os cenarios exclusivos do original
_B0 = json.load(open(f'videos/{ID}/beats.json', encoding='utf-8')); ID = _B0.get('versao_de') or ID
F4 = f'referencias/{ID}/folha4_pesquisa.md'
SEC = ['geografia', 'cenarios', 'ambientacao', 'vestimentas', 'objetos', 'veiculos', 'animais', 'utensilios']
if not os.path.exists(F4): ERR.append(f'sem folha 4 ({F4}): rode python3 pesquisa_historica.py {ID} e preencha')
else:
    t = open(F4, encoding='utf-8').read(); import unicodedata
    nz = lambda s: unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    blocos = {nz(m.group(1)): m.group(2) for m in re.finditer(r'^## (.+?)\n(.*?)(?=^## |\Z)', t, re.S | re.M)}
    for s in SEC:
        b = next((v for k, v in blocos.items() if k.startswith(s)), None)
        itens = [l for l in (b or '').splitlines() if l.strip().startswith('-') and len(l.strip()) > 8]
        if not itens: ERR.append(f'folha 4: secao "{s}" vazia')
        elif not any(re.search(r'\[\d+\]|\[img\]', l) for l in itens): ERR.append(f'folha 4: secao "{s}" sem citar fonte [n]')
    amb = next((v for k, v in blocos.items() if k.startswith('ambientacao')), '') if os.path.exists(F4) else ''
    if os.path.exists(F4) and not re.search(r'#[0-9a-fA-F]{6}', amb): ERR.append('folha 4: "Ambientacao" sem a PALETA da epoca em hex (ex.: pradaria dourada #c8ad62), tirada das fotos de referencia')
if not os.path.exists(f'referencias/{ID}/moodboard_revisado.txt'): ERR.append('moodboard nao revisado: olhe referencias/<id>/moodboard.jpg, ponha as imagens fora do tema em prints_ruins.txt e escreva em moodboard_revisado.txt o que as fotos ensinaram (cor, forma, roupa)')
pj = f'referencias/{ID}/pesquisa.json'
if os.path.exists(pj):
    P = json.load(open(pj)); nf = len(P.get('fontes', []))
    if nf < 3: ERR.append(f'so {nf} fonte(s) de texto (minimo 3)')
    if not os.path.exists(f'referencias/{ID}/moodboard.jpg'): ERR.append('sem moodboard de imagens da epoca')
else: ERR.append('pesquisa.json ausente (pesquisa_historica.py nao rodou)')
B = _B0
sets = {B.get('set')} | {b.get('set') for b in B['beats'] if b.get('set')}
gen = sorted(s for s in sets if s and not s.startswith(f'v_{ID}'))
if gen: ERR.append(f'cenario generico reaproveitado: {gen} -> crie cenarios exclusivos "v_{ID}_<nome>" em web/sets/v_{ID}.js')
SF = f'web/sets/v_{ID}.js'
if not os.path.exists(SF): ERR.append(f'arquivo de cenario exclusivo ausente: {SF}')
else:
    meus = set(re.findall(r"SETDEF\['(v_[a-z0-9_]+)'\]", open(SF).read()))
    falt = sorted(s for s in sets if s and s.startswith('v_') and s not in meus)
    if falt: ERR.append(f'cenarios citados mas nao definidos em {SF}: {falt}')
    for o in glob.glob('web/sets/v_*.js'):
        if o == SF: continue
        dup = meus & set(re.findall(r"SETDEF\['(v_[a-z0-9_]+)'\]", open(o).read()))
        if dup: ERR.append(f'cenario {sorted(dup)} ja existe em {o} (outro video)')
        if open(o).read() == open(SF).read(): ERR.append(f'{SF} e copia de {o}')
    kits = {k for k in re.findall(r"'(kit/v_[a-z0-9_]+)'", open(SF).read()) if not k.endswith('_')}
    if not glob.glob(f'web/assets/library/kit/v_{ID}_*.glb'): ERR.append(f'nenhum modelo exclusivo (kit/v_{ID}_*.glb): rode o script blender/v_{ID}.py')
    for k in kits:
        if not os.path.exists(f'web/assets/library/{k}.glb'): ERR.append(f'modelo exclusivo ausente: {k}.glb')
        elif not k.startswith(f'kit/v_{ID}_'): ERR.append(f'modelo {k} nao e deste video (prefixo kit/v_{ID}_)')
print('\n'.join('FALHA: ' + e for e in ERR) or 'pesquisa com fontes OK; cenarios exclusivos OK')
print('PESQUISA/CENARIO OK' if not ERR else 'BLOQUEADO (pesquisa/cenario)'); sys.exit(1 if ERR else 0)
