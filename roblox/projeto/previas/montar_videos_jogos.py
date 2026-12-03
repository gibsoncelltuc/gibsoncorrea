# Junta os quadros do Blender de cada jogo novo num mp4 com título e textos de jogo (letra grossa, contorno preto).
# Uso: python3 montar_videos_jogos.py [cena ...]   (depois de: blender -b -P previas_9_jogos.py -- <cena>)
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.path.join(AQUI, '..', '..', 'jogos_novos')
F = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
# cena: (pasta de quadros, nome do jogo/arquivo, título, subtítulo, [(texto, início, fim, tamanho, y)])
JOGOS = {
    'ninho': ('j1_ninho', 'Ninho_das_Nuvens', 'NINHO DAS NUVENS', 'choque, crie e voe com seu Nuvlin',
              [('CHOCANDO O OVO DE NUVEM...', 0.6, 3.5, 30, 'h*0.70'), ('LENDÁRIO!', 3.7, 6.4, 52, 'h*0.66'),
               ('NUVLIN ARCO-ÍRIS', 3.9, 6.4, 34, 'h*0.66+62'), ('CRIE, CUIDE E VOE JUNTO', 6.6, 8, 30, 'h*0.70')]),
    'esteira': ('j2_esteira', 'Esteira_dos_Esquisitos', 'ESTEIRA DOS ESQUISITOS', 'compre, lucre e roube',
                [('COMPRADO! ABACAXI DE ÓCULOS', 1.4, 2.9, 26, 'h*0.70'), ('+ 250 por segundo', 3.1, 4.6, 34, 'h*0.70'),
                 ('ROUBARAM SEU ABACAXI!', 5.0, 6.5, 32, 'h*0.70'), ('ROUBE DE VOLTA!', 6.6, 8, 42, 'h*0.70')]),
    'vila': ('j3_vila', 'Vila_Mare', 'VILA MARÉ', 'uma cidade na praia para viver sua história',
             [('ESCOLHA SUA CASA', 3.5, 5.5, 38, 'h*0.72'), ('SEU CARRO, SEU EMPREGO', 5.6, 8, 32, 'h*0.70'),
              ('SEJA QUEM VOCÊ QUISER', 6.6, 8, 32, 'h*0.70+50')]),
    'mares': ('j4_mares', 'Mares_de_Ambar', 'MARES DE ÂMBAR', 'piratas, ilhas e frutas de poder',
              [('FRUTA DO TROVÃO DE ÂMBAR', 2.4, 3.6, 28, 'h*0.72'), ('PODER DESPERTADO!', 3.7, 4.4, 40, 'h*0.72'),
               ('O LEVIATÃ ACORDOU!', 4.4, 5.8, 38, 'h*0.72'), ('RAJADA DE ÂMBAR!', 5.8, 7.2, 40, 'h*0.72'),
               ('CHEFE DERROTADO', 7.2, 8, 36, 'h*0.72')]),
    'luz': ('j5_luz', 'Quem_Apagou_a_Luz', 'QUEM APAGOU A LUZ?', 'um dos convidados é o culpado',
            [('APAGÃO!', 3.0, 4.6, 56, 'h*0.45'), ('O CONVIDADO VIROU ESTÁTUA!', 4.7, 6.2, 28, 'h*0.74'),
             ('QUEM FOI?', 6.3, 8, 56, 'h*0.74')]),
    'mina': ('j6_mina', 'Mina_dos_Bichinhos', 'MINA DOS BICHINHOS', 'quebre cristais, colecione pets',
             [('+ 1.250 MOEDAS', 2.0, 4.6, 40, 'h*0.70'), ('OVO DOURADO!', 4.9, 6.2, 44, 'h*0.70'),
              ('PET GIGANTE DOURADO!', 6.3, 8, 36, 'h*0.70')]),
    'jardim': ('j7_jardim', 'Jardim_em_Guerra', 'JARDIM EM GUERRA', 'defenda a horta dos besouros',
               [('ONDA 10', 2.2, 4.0, 52, 'h*0.70'), ('CHEFE: BESOURO REI', 4.1, 7.2, 36, 'h*0.70'),
                ('VITÓRIA!', 7.35, 8, 60, 'h*0.45')]),
    'duelo': ('j8_duelo', 'Duelo_Relampago', 'DUELO RELÂMPAGO', '1 contra 1 na arena de tinta',
              [('PLACAR 4 x 4', 1.0, 2.6, 34, 'h*0.78'), ('ÚLTIMO PONTO!', 2.6, 4.4, 40, 'h*0.78'),
               ('ACERTOU!', 5.4, 6.2, 56, 'h*0.45'), ('AZUL VENCEU 5 x 4', 6.3, 8, 40, 'h*0.74')]),
    'ladeira': ('j9_ladeira', 'Ladeira_Louca', 'LADEIRA LOUCA', 'corrida de kart morro abaixo',
                [('3', 0.1, 0.6, 80, 'h*0.42'), ('2', 0.6, 1.1, 80, 'h*0.42'), ('1', 1.1, 1.6, 80, 'h*0.42'), ('JÁ!', 1.6, 2.2, 80, 'h*0.42'),
                 ('CAPOTOU! +50 ESTILO', 3.6, 5.2, 34, 'h*0.70'), ('RAMPA!', 5.0, 6.2, 52, 'h*0.42'), ('1º LUGAR!', 7.0, 8, 52, 'h*0.70')]),
}

def esc(t):
    return t.replace(':', '\\:').replace("'", "’")

def montar(cena):
    pasta, arq, tit, sub, textos = JOGOS[cena]
    base = f"drawtext=fontfile={F}:fontcolor=white:borderw=4:bordercolor=black"
    fil = ["eq=saturation=1.35:contrast=1.22:brightness=-0.03", "vignette=angle=PI/5"]
    fil.append(f"{base}:text='{esc(tit)}':fontsize={min(40, int(470 / (len(tit) * 0.72)))}:x=(w-tw)/2:y=70:enable='lt(t,3.2)'")
    fil.append(f"{base}:text='{esc(sub)}':fontsize=20:x=(w-tw)/2:y=122:enable='lt(t,3.2)'")
    fil.append(f"{base}:text='{esc(tit)}':fontsize=22:fontcolor=white@0.85:x=(w-tw)/2:y=36:enable='gte(t,3.2)'")
    for (tx, a, b, tam, y) in textos:
        fil.append(f"{base}:text='{esc(tx)}':fontsize={tam}:fontcolor=yellow:x=(w-tw)/2:y={y}:enable='between(t,{a},{b})'")
    fil.append(f"{base}:text='PRÉVIA (Blender) - {esc(tit.title())}':fontsize=15:borderw=2:x=(w-tw)/2:y=h-34")
    os.makedirs(os.path.join(SAIDA, arq), exist_ok=True)
    saida = os.path.join(SAIDA, arq, arq + '.mp4')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-framerate', '24', '-i', os.path.join(AQUI, 'quadros', pasta, 'q_%04d.png'),
                    '-vf', ','.join(fil), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '24', '-preset', 'slow', '-movflags', '+faststart', saida], check=True)
    print(saida, os.path.getsize(saida) // 1024, 'KB')

for c in (sys.argv[1:] or JOGOS):
    montar(c)
