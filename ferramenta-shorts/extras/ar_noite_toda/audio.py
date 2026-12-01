# trilha final (69,867 s): musica (alta no gancho, baixa sob a voz) + narracao + efeitos na metade do nivel da voz
import json, subprocess, numpy as np, wave
SR=48000; H=121/30; DUR=2096/30; N=int(DUR*SR)
def load(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
    return np.frombuffer(raw,dtype=np.float32).astype(np.float64)
def rms(x): return np.sqrt(np.mean(x**2)+1e-12)
t_=lambda d: np.arange(int(d*SR))/SR
def env(d,a=.005,r=None):
    t=t_(d); r=r or d; return np.minimum(1,t/a)*np.exp(-t/(r/4))
rng=np.random.default_rng(7)
def lp(x,k):
    y=np.cumsum(x); y[k:]=y[k:]-y[:-k]; return y/k
def S(kind):
    if kind=='pop': t=t_(.12); return np.sin(2*np.pi*(520*t+900*t*t))*env(.12,r=.12)*.8
    if kind=='tick': t=t_(.04); return np.sin(2*np.pi*1800*t)*env(.04,r=.04)*.4
    if kind=='click': t=t_(.06); return (np.sin(2*np.pi*900*t)+rng.normal(0,.3,t.size))*env(.06,r=.05)*.7
    if kind=='ding': t=t_(.9); return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1976*t)+.25*np.sin(2*np.pi*2637*t))*env(.9,r=.9)*.5
    if kind=='cash': t=t_(1.0); a=(np.sin(2*np.pi*1568*t)+.5*np.sin(2*np.pi*2093*t))*env(1.0,r=.8)*.45; b=np.zeros_like(a); k=int(.11*SR); b[k:]=a[:-k]*1.1; return a+b
    if kind=='boom': t=t_(.5); return np.sin(2*np.pi*(95*t-70*t*t))*env(.5,r=.5)*1.2+lp(rng.normal(0,1,t.size),40)*env(.5,r=.15)*.8
    if kind=='thud': t=t_(.25); return np.sin(2*np.pi*(140*t-150*t*t))*env(.25,r=.25)*1.1
    if kind in('whoosh','cut'):
        d=.45 if kind=='whoosh' else .22; t=t_(d); n=rng.normal(0,1,t.size); x=lp(n,24)-lp(n,220); return x*np.sin(np.pi*t/d)**2*(4.5 if kind=='whoosh' else 2.6)
    if kind=='zap': t=t_(.35); return np.sign(np.sin(2*np.pi*(180+900*t)*t))*(.5+.5*np.sin(2*np.pi*55*t))*env(.35,r=.3)*.35
    if kind=='alarm': t=t_(.62); return np.sin(2*np.pi*2100*t)*(np.sin(2*np.pi*4.8*t)>0)*np.minimum(1,(.62-t)/.02)*.35
    if kind=='creak': t=t_(.4); return np.sin(2*np.pi*(260+500*t)*t+3*np.sin(2*np.pi*31*t))*np.sin(np.pi*t/.4)*.35
    if kind=='motor': t=t_(1.6); return (np.sign(np.sin(2*np.pi*72*t))*.25+np.sin(2*np.pi*144*t)*.3)*np.sin(np.pi*t/1.6)**.5*(.7+.3*np.sin(2*np.pi*13*t))
voz=load('voz.mp3'); mus=load('../../assets_audio/backfootextended.ogg')
voz*=0.16/rms(voz[np.abs(voz)>.01])            # nivel de referencia da voz
mix=np.zeros(N); v0=int((H+.12)*SR); mix[v0:v0+voz.size]+=voz[:N-v0]
mus=mus[int(2*SR):int(2*SR)+N]*(0.16/rms(mus))
g=np.full(N,.20); h=int(H*SR); g[:h]=.95; k=int(.25*SR); g[h:h+k]=np.linspace(.95,.20,k)   # musica: cheia no gancho, baixa sob a voz
fo=int(1.2*SR); g[-fo:]*=np.linspace(1,0,fo); fi=int(.05*SR); g[:fi]*=np.linspace(0,1,fi); mix+=mus*g
fx=np.zeros(N)
def put(kind,t,gain=1.0):
    s=S(kind)*gain; i=int(t*SR); j=min(N,i+s.size)
    if i<N: fx[i:j]+=s[:j-i]
for e in json.load(open('sfx.json')): put(e['k'],H+e['t'],.5 if e['k'] in('cut','tick') else 1)
put('boom',0,1.2); put('whoosh',46/30-.2); put('whoosh',H-.3,1.3); put('ding',H-.02,.8)
mix+=fx*0.16*.5/0.35                             # efeitos ~ metade do nivel da voz
mix=np.tanh(mix*1.9)/np.tanh(1.9)*.89           # limitador suave
w=wave.open('work/audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.repeat(mix[:,None],2,1)*32767).astype('<i2').tobytes()); w.close(); print('pico',np.abs(mix).max(),'dur',N/SR)
