"""VALIDADOR DA FORMULA DE RETENCAO (passo 4 do video LABS).
uso: python3 roteiro_formula.py <roteiro.txt | videos/<id>/beats.json> [--dur 30]
Formula: GANCHO absurdo (frase 1, sem introducao) -> ANO + LUGAR (frases 1-3) -> ESCALADA (2-4 batidas) -> VIRADA ("E se...", "Olha o que acontece...",
"Mas...", "So que...") -> FECHAMENTO seco (ultima frase curta e ironica). Densidade alvo: ~86 palavras / 30 s (2,6-3,4 pal/s; a skill aceita ate 3,7).
Sai com codigo 1 se reprovar; imprime o motivo e como corrigir."""
import sys, re, json, unicodedata
nz = lambda s: unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
ABERTURA_FRACA = r'^(ola|oi|voce sabia|neste video|hoje|vamos|era uma vez|antigamente|ha muito tempo|em um certo|imagine)'
VIRADA = r'\b(e se|olha o que acontece|so que|mas|porem|so tem um problema|acontece que|o detalhe|ninguem)\b'
ABSURDO = r'\b(quase|inteir[oa]|guerra|unico|nunca|ninguem|so|apenas|por causa de|duas vezes|um porco|um balde|um cachorro|sem querer|acidente|errado|ao contrario)\b'
def frases(t): return [f.strip() for f in re.split(r'(?<=[.!?])\s+', t.strip()) if f.strip()]
def main():
    src = sys.argv[1]; dur = float(sys.argv[sys.argv.index('--dur') + 1]) if '--dur' in sys.argv else None
    if src.endswith('.json'): b = json.load(open(src)); txt = ' '.join(x['say'] for x in b['beats'])
    else: txt = open(src).read()
    F = frases(txt); n = len(re.findall(r"\w+", txt)); f1 = nz(F[0]) if F else ''; ok, R = True, []
    def falha(m, como): nonlocal ok; ok = False; R.append(f'FALHA: {m}\n   -> {como}')
    if re.match(ABERTURA_FRACA, f1): falha('a 1a frase tem introducao (' + F[0][:40] + ')', 'comece direto no absurdo: "Um porco quase comecou uma guerra entre os EUA e a Inglaterra."')
    if not re.search(ABSURDO, f1): R.append('AVISO: o gancho nao tem palavra de absurdo/contraste (quase, unico, guerra, por causa de...). Confira se a 1a frase choca.')
    if len(F[0].split()) > 18: falha(f'gancho longo ({len(F[0].split())} palavras)', 'gancho com ate 15 palavras')
    ini = nz(' '.join(F[:3]))
    if not re.search(r'\b(1[0-9]{3}|20[0-9]{2}|seculo|mil e|mil novecentos|mil oitocentos)', ini): falha('sem ANO nas 3 primeiras frases', 'diga o ano logo apos o gancho ("Ilha de San Juan, 1859.")')
    if not re.search(r'\b(ilha|cidade|reino|pais|vila|fazenda|rio|mar|porto|em [A-Z]|na [A-Z]|no [A-Z])', ' '.join(F[:3])) and not re.search(r'\b[A-Z][a-z]+\b', ' '.join(x.split(' ', 1)[-1] for x in F[1:3])):
        R.append('AVISO: lugar nao identificado nas 3 primeiras frases')
    meio = nz(' '.join(F[2:-1]))
    if len(F) < 5: falha(f'so {len(F)} frases: falta escalada', '2 a 4 frases de escalada, cada uma maior que a anterior')
    if not re.search(VIRADA, meio + ' ' + nz(F[-2] if len(F) > 1 else '')): falha('sem VIRADA', 'introduza a explicacao com "E se..." / "Olha o que acontece..." / "So que..."')
    if len(F[-1].split()) > 14: falha(f'fechamento longo ({len(F[-1].split())} palavras)', 'feche seco, ate 12 palavras ("O unico morto dessa guerra foi o porco.")')
    if dur:
        wps = n / dur
        if not 2.5 <= wps <= 3.8: falha(f'densidade {wps:.2f} palavras/s ({n} palavras em {dur:.0f} s)', f'mire em {int(dur * 2.9)}-{int(dur * 3.3)} palavras para {dur:.0f} s (narracao rapida, quase sem pausa)')
    else: R.append(f'INFO: {n} palavras -> ~{n / 2.9:.0f} s a 2,9 pal/s (86 palavras ~ 30 s)')
    print(f'{n} palavras, {len(F)} frases'); print('\n'.join(R) or 'tudo certo')
    print('ROTEIRO OK' if ok else 'ROTEIRO REPROVADO'); sys.exit(0 if ok else 1)
if __name__ == '__main__': main()
