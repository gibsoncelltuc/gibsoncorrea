# linha do tempo -> work/d.json + data.js (trechos, inicio de cada fala e palavras da legenda com tempo)
import json, re
SEG=[("gancho",0,5.0),("s1",5.0,10.1),("s2",10.1,15.8),("s3",15.8,22.0),("s4",22.0,28.5),("s5",28.5,31.1),("ela",31.1,41.1),("fim",41.1,49.1)]
F0={"f1":5.45,"f2":10.35,"f3":16.05,"f4":22.25,"f5":28.7,"f6":41.6}
P=json.load(open('work/palavras.json')); FAL={f['id']:f['txt'] for f in json.load(open('falas.json'))}
KEY={"ibiza","lago","loteamento","bom","jardim","itaituba","pará","lotes","limitados","estratégica","abertas","lazer","praia","areia","sombra","morar","assim","existe","outro","sexta","quatro","dezembro","whatsapp","cadastro","wellen"}
words=[]; g=0
for fid in sorted(F0):
    toks=FAL[fid].split(); ws=P[fid]; assert len(toks)==len(ws),(fid,len(toks),len(ws)); n=0; ch=0
    for tk,w in zip(toks,ws):
        x=tk.upper()
        if n and (n>=3 or ch+len(x)>16): g+=1; n=0; ch=0
        words.append({"x":x,"t":round(F0[fid]+w["t"],3),"d":round(w["d"],3),"g":g,"k":1 if re.sub(r"[^\wÀ-ú]","",tk.lower()) in KEY else 0,"f":fid})
        n+=1; ch+=len(x)+1
        if re.search(r"[.?!:,]$",tk): g+=1; n=0; ch=0
    g+=1
    fim=F0[fid]+ws[-1]["t"]+ws[-1]["d"]; seg=[s for s in SEG if s[1]<=F0[fid]<s[2]][0]; assert fim<seg[2]-.1,(fid,fim,seg)
json.dump({"v0":0,"dur":SEG[-1][2],"seg":{n:[a,b] for n,a,b in SEG},"f0":F0,"words":words},open('work/d.json','w'),ensure_ascii=False)
open('data.js','w').write("const DATA="+open('work/d.json').read()+";\n"); print(len(words),'palavras; duracao',SEG[-1][2])
