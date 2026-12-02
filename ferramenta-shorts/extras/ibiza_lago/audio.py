# trilha do video Ibiza do Lago (48,8 s): voz real da Wellen (abertura e chamada) + bonequinha (voz neural) + musica + efeitos
import json, subprocess, numpy as np, wave
SR=48000; D=json.load(open('work/d.json')); SEG=D['seg']; F0=D['f0']; DUR=D['dur']; N=int(DUR*SR)
def load(path,ss=None,t=None):
    cmd=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-t',str(t)] if t else [])+['-i',path,'-f','f32le','-ac','1','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,dtype=np.float32).astype(np.float64)
def rms(x): return np.sqrt(np.mean(x**2)+1e-12)
# efeitos sintetizados: mesmas funcoes do video anterior
src=open('../ar_noite_toda/audio.py').read(); ns={}
exec(src[:src.index("voz=load(")].replace("H=121/30; DUR=2096/30; N=int(DUR*SR)","H=0"),ns); S=ns['S']
G={'pop':2.7,'tick':1.0,'click':1.34,'ding':2.34,'cash':1.84,'boom':1.15,'thud':1.78,'whoosh':0.36,'cut':0.38,'zap':1.99}
mix=np.zeros(N)
def put(x,t,g=1.0):
    i=int(t*SR); j=min(N,i+x.size)
    if 0<=i<N: mix[i:j]+=x[:j-i]*g
def fade(x,a=.05,b=.25):
    x=x.copy(); na,nb=int(a*SR),int(b*SR); x[:na]*=np.linspace(0,1,na); x[-nb:]*=np.linspace(1,0,nb); return x
ela=load('fontes/wellen.mov'); ref=ela[:int(17*SR)]; k=0.16/rms(ref[np.abs(ref)>.02])
put(fade(ela[:int(5.0*SR)]*k,.02,.3),0)                                   # "Por que esperar ate o lancamento..."
put(fade(ela[int(7.0*SR):int(17.05*SR)]*k,.15,.25),SEG['ela'][0])          # "Ja e dia 4 de dezembro... me chame agora mesmo..."
for f,t0 in F0.items():
    v=load(f'work/{f}.mp3'); put(v*0.17/rms(v[np.abs(v)>.01]),t0)
mus=load('work/musica_original.m4a',10.5,DUR+1)[:N]; mus*=0.16/rms(mus)
g=np.zeros(N); T=np.arange(N)/SR
def ramp(t0,t1,a,b): m=(T>=t0)&(T<t1); g[m]=a+(b-a)*(T[m]-t0)/(t1-t0)
E=SEG['ela'][0]; Fm=SEG['fim'][0]
ramp(4.7,5.2,0,.30); ramp(5.2,5.45,.30,.17); g[(T>=5.45)&(T<E-.25)]=.17; ramp(E-.25,E+.15,.17,0)
ramp(Fm-.3,Fm+.2,0,.17); g[(T>=Fm+.2)&(T<Fm+6.2)]=.17; ramp(Fm+6.2,Fm+6.7,.17,.5); g[(T>=Fm+6.7)&(T<DUR-.8)]=.5; ramp(DUR-.8,DUR,.5,0)
mix+=mus*g
fx=np.zeros(N)
for e in json.load(open('sfx.json')):
    s=S(e['k'])*G.get(e['k'],1); i=int(e['t']*SR); j=min(N,i+s.size)
    if 0<=i<N: fx[i:j]+=s[:j-i]
mix+=np.tanh(fx*0.16*0.95/.7)*.7
mix=np.tanh(mix*1.9)/np.tanh(1.9)*.89
w=wave.open('work/audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.repeat(mix[:,None],2,1)*32767).astype('<i2').tobytes()); w.close(); print('pico',round(float(np.abs(mix).max()),2),'dur',N/SR)
