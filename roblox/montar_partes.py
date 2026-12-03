# Divide a pasta skill_roblox_jogos/ em zips de até ~23 MB (skill_roblox_jogos_parte1.zip, parte2...).
# Cada parte abre sozinha; descompactando todas na mesma pasta a skill fica inteira. Nada é deixado de fora.
# Uso: cd roblox && python3 montar_partes.py
import os, zipfile, glob
LIMITE = 23 * 1024 * 1024
S = 'skill_roblox_jogos'
for v in glob.glob(S + '_parte*.zip'): os.remove(v)
arqs = sorted(os.path.join(r, f) for r, _, fs in os.walk(S) for f in fs)
n, zf, partes = 0, None, []
for a in arqs:
    if zf is None or zf.fp.tell() + os.path.getsize(a) > LIMITE:
        if zf: zf.close()
        n += 1; nome = f'{S}_parte{n}.zip'; partes.append(nome)
        zf = zipfile.ZipFile(nome, 'w', zipfile.ZIP_DEFLATED, compresslevel=9)
    zf.write(a)
zf.close()
total = len(partes)
for p in partes:  # cada parte leva um aviso de quantas são
    with zipfile.ZipFile(p, 'a') as z:
        z.writestr(f'{S}/LEIA_AS_PARTES.txt', f'Esta skill vem em {total} partes ({", ".join(partes)}).\n'
                   'Descompacte TODAS na mesma pasta: elas se juntam sozinhas em skill_roblox_jogos/.\n')
    print(p, '%.1f MB' % (os.path.getsize(p) / 1048576))
