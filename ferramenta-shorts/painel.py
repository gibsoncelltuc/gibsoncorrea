"""painel.py -- PAINEL DE PROGRESSO dos videos (30/11, pedido do Gibson): le os arquivos/logs da fabrica e gera canal/painel.html (+ texto no terminal).
uso: python3 painel.py [ids...]   (padrao: os 4 episodios de Wars in 60 Seconds)"""
import os, json, glob, re, sys, time, html
os.chdir(os.path.dirname(os.path.abspath(__file__)))
IDS = sys.argv[1:] or ['ww1en', 'ww2en', 'ruaen', 'euairan']
NOMES = {'ww1en': 'EP 01 · World War I', 'ww2en': 'EP 02 · World War II', 'ruaen': 'EP 03 · Russia vs Ukraine', 'euairan': 'EP 04 · USA vs Iran', 'porco30': 'EP 06 · The Pig War (PT)', 'porco30en': 'EP 06 · The Pig War'}
ETAPAS = [('pesquisa', 'Pesquisa', 8), ('roteiro', 'Roteiro', 8), ('cenarios', 'Cenários 3D', 10), ('voz', 'Voz', 4), ('enquadramento', 'Enquadramento', 8), ('fisica', 'Física', 4), ('storyboard', 'Storyboard aprovado', 8), ('render', 'Render', 36), ('acabamento', 'Acabamento + QA', 8), ('entregue', 'Entregue', 6)]
def ex(p): return os.path.exists(p)
def estado(i):
    st = f'stories/{i}'; e = {}
    e['pesquisa'] = 1.0 if ex(f'referencias/{i}/folha4_pesquisa.md') and ex(f'referencias/{i}/moodboard_revisado.txt') else 0.3 if ex(f'referencias/{i}/fontes') else 0
    try: e['roteiro'] = 1.0 if len(json.load(open(f'videos/{i}/beats.json')).get('beats', [])) > 3 else 0
    except Exception: e['roteiro'] = 0
    e['cenarios'] = 1.0 if ex(f'web/sets/v_{i}.js') and glob.glob(f'web/assets/library/kit/v_{i}_*.glb') else 0
    e['voz'] = 1.0 if ex(f'{st}/voice.mp3') else 0
    e['enquadramento'] = 1.0 if ex(f'{st}/stages/fit') else 0
    lf = f'logs/fisica_{i}.txt'; e['fisica'] = 1.0 if ex(lf) and 'CARTAS: 0 ' in open(lf).read() else 0.5 if ex(lf) else 0
    ok = open(f'{st}/STORYBOARD_OK').read().strip() if ex(f'{st}/STORYBOARD_OK') else ''
    try: h3 = json.load(open(f'{st}/folhas.json'))['hash_producao']
    except Exception: h3 = None
    e['storyboard'] = 1.0 if ok and ok == h3 else 0.5 if ex(f'{st}/AGUARDA_STORYBOARD') else 0
    try: tot = int(json.load(open(f'{st}/work/phrases.json')).get('frames30') or 0)
    except Exception: tot = 0
    fin = sorted(glob.glob(f'out/{i}/*.mp4')); final = [f for f in fin if not f.endswith('.fin.mp4')]
    log = open(f'logs/make_{i}.log').read() if ex(f'logs/make_{i}.log') else ''
    ult = log.strip().splitlines()[-1] if log.strip() else ''
    m = re.findall(r'(\d+)/(\d+) quadros', log[-4000:]); segs = re.findall(r'\[(\d+)/(\d+)\]', log[-4000:])
    rend = 0.0
    if ex(f'{st}/DONE') or 'PRONTO out/' in log[-600:]: rend = 1.0
    elif segs: a, b = map(int, segs[-1]); rend = 0.85 + 0.15 * a / max(1, b)
    elif m: a, b = map(int, m[-1]); rend = 0.85 * a / max(1, b)
    e['render'] = rend if e['storyboard'] == 1.0 or rend == 1.0 else 0
    e['acabamento'] = 1.0 if ('QA OK' in log[-3000:] and final) or ex(f'{st}/DONE') else 0.5 if 'acabamento' in log[-800:] or 'loudness medida' in log[-800:] else 0
    e['entregue'] = 1.0 if ex(f'{st}/ENTREGUE') else 0
    pct = sum(w * e[k] for k, _, w in ETAPAS) / sum(w for _, _, w in ETAPAS)
    agora = next((n for k, n, w in ETAPAS if e[k] < 1.0), 'Concluído')
    return e, pct, agora, re.sub(r'^\d\d:\d\d:\d\d ', '', ult)[:90]
rows = [(i,) + estado(i) for i in IDS if ex(f'videos/{i}')]
for i, e, p, ag, u in rows:
    bar = '█' * int(p * 24) + '░' * (24 - int(p * 24)); print(f'{NOMES.get(i, i):28s} {bar} {p * 100:5.1f}%  agora: {ag}')
cards = []
for i, e, p, ag, u in rows:
    steps = ''.join(f'<li class="st s{"ok" if e[k] >= 1 else "run" if e[k] > 0 else "no"}"><span class="dot"></span><span class="lb">{html.escape(n)}</span><span class="v">{"✓" if e[k] >= 1 else f"{int(e[k] * 100)}%" if e[k] > 0 else ""}</span></li>' for k, n, w in ETAPAS)
    cards.append(f'''<article class="card"><header><h2>{html.escape(NOMES.get(i, i))}</h2><span class="pill {"done" if p >= 0.999 else "run"}">{html.escape(ag)}</span></header>
<div class="bar" role="progressbar" aria-valuenow="{p * 100:.0f}" aria-valuemin="0" aria-valuemax="100"><div class="fill" style="width:{p * 100:.1f}%"></div></div>
<div class="pct">{p * 100:.0f}<small>%</small></div><ol class="steps">{steps}</ol><p class="log">{html.escape(u)}</p></article>''')
tot = sum(p for _, _, p, _, _ in rows) / max(1, len(rows))
page = f'''<title>War Map Factory</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;600&family=JetBrains+Mono:wght@500&display=swap">
<style>
/* layout: um painel de sala de operacoes -- totais no topo, um cartao por episodio com barra e as etapas da linha de producao */
:root {{ --bg: #eef0ea; --card: #fbfbf7; --ink: #1d2219; --mut: #626a5a; --line: #d6d9cc; --acc: #b5432b; --ok: #3f7a3a; --run: #c08a1e; --trk: #dfe2d6;
  --fd: "Archivo Black", Impact, "Arial Black", sans-serif; --fb: "Inter", system-ui, sans-serif; --fm: "JetBrains Mono", ui-monospace, monospace; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg: #12150f; --card: #1b1f17; --ink: #e8eadf; --mut: #9aa28c; --line: #2e3427; --acc: #e0694e; --ok: #6fb865; --run: #e0aa3e; --trk: #2a3024; color-scheme: dark; }} }}
:root[data-theme="dark"] {{ --bg: #12150f; --card: #1b1f17; --ink: #e8eadf; --mut: #9aa28c; --line: #2e3427; --acc: #e0694e; --ok: #6fb865; --run: #e0aa3e; --trk: #2a3024; color-scheme: dark; }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--fb); padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); padding-block: 20px 40px; }}
.wrap {{ max-width: 760px; margin: 0 auto; display: grid; gap: 16px; }}
.top h1 {{ font-family: var(--fd); font-size: clamp(26px, 6vw, 40px); margin: 0; letter-spacing: .5px; text-wrap: balance; }}
.top p {{ margin: 4px 0 0; color: var(--mut); font-size: 13px; font-family: var(--fm); }}
.total {{ display: flex; align-items: baseline; gap: 10px; }}
.total b {{ font-family: var(--fd); font-size: 44px; color: var(--acc); font-variant-numeric: tabular-nums; }}
.card {{ background: var(--card); border: 1px solid var(--line); border-radius: 10px; padding: 16px; display: grid; gap: 10px; min-width: 0; }}
.card header {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px; align-items: center; }}
h2 {{ font-family: var(--fd); font-size: 18px; margin: 0; letter-spacing: .3px; }}
.pill {{ font-size: 12px; font-weight: 600; padding: 3px 10px; border-radius: 99px; text-transform: uppercase; letter-spacing: .6px; }}
.pill.run {{ color: var(--run); border: 1px solid var(--run); }} .pill.done {{ color: var(--ok); border: 1px solid var(--ok); }}
.bar {{ height: 14px; background: var(--trk); border-radius: 7px; overflow: hidden; }}
.fill {{ height: 100%; background: repeating-linear-gradient(135deg, var(--acc) 0 10px, color-mix(in srgb, var(--acc) 82%, #000) 10px 20px); }}
.pct {{ font-family: var(--fd); font-size: 28px; font-variant-numeric: tabular-nums; }} .pct small {{ font-size: 16px; color: var(--mut); }}
.steps {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 6px 14px; }}
.st {{ display: flex; align-items: center; gap: 8px; font-size: 13px; }} .st .lb {{ flex: 1; min-width: 0; }}
.st .v {{ font-family: var(--fm); font-size: 12px; color: var(--mut); }}
.dot {{ width: 10px; height: 10px; border-radius: 50%; border: 2px solid var(--line); flex: none; }}
.sok .dot {{ background: var(--ok); border-color: var(--ok); }} .srun .dot {{ background: var(--run); border-color: var(--run); }} .sno {{ color: var(--mut); }}
.log {{ margin: 0; font-family: var(--fm); font-size: 11px; color: var(--mut); overflow-wrap: anywhere; }}
</style>
<div class="wrap"><section class="top"><h1>WAR MAP · FÁBRICA</h1><p>Wars in 60 Seconds · atualizado {time.strftime('%d/%m %H:%M')} UTC</p></section>
<div class="total"><b>{tot * 100:.0f}%</b><span>dos 4 episódios concluído</span></div>
{''.join(cards)}</div>'''
os.makedirs('canal', exist_ok=True); open('canal/painel.html', 'w').write(page); print('-> canal/painel.html')
