# trilha final (69,867 s): dublagem do gancho + narracao (voz feminina) + efeitos nitidos; musica so de fundo, bem baixa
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
def click(n=96): return np.concatenate([rng.normal(0,1,n)*np.linspace(1,0,n), ])
def bell(d,fs,amps,r): t=t_(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/(r*(1-.12*i))) for i,(f,a) in enumerate(zip(fs,amps)))
def hp(x,k=30): return x-lp(x,k)
def sweep(d,f0,f1):
    t=t_(d); n=rng.normal(0,1,t.size); out=np.zeros_like(t); fc=f0*(f1/f0)**(t/d); ph=np.cumsum(2*np.pi*fc/SR)
    return hp(n,8)*(.55+.45*np.sin(ph))*np.sin(np.pi*t/d)**2 + .5*lp(n,6)*np.sin(ph*.5)*np.sin(np.pi*t/d)**2
def S(kind):
    if kind=='pop':                       # "bloop" curto e brilhante
        t=t_(.11); x=np.sin(2*np.pi*(380*t+3300*t*t))*np.minimum(1,t/.002)*np.exp(-t/.03); x[:96]+=click()*.5; return x
    if kind=='tick': t=t_(.03); x=np.sin(2*np.pi*2600*t)*np.exp(-t/.006); x[:64]+=click(64)*.6; return x*.7
    if kind=='click': t=t_(.09); x=np.sin(2*np.pi*1500*t)*np.exp(-t/.008); k=int(.05*SR); x[k:]+=(np.sin(2*np.pi*1100*t)*np.exp(-t/.008))[:t.size-k]; x[:96]+=click(); return x
    if kind=='ding': return bell(1.1,[1568,3136,4704,6272],[1,.5,.28,.14],.28)*.75
    if kind=='cash':                      # caixa registradora: chacoalho + dois sinos
        d=1.2; x=np.zeros(int(d*SR)); sh=hp(rng.normal(0,1,int(.09*SR)),6)*np.exp(-t_(.09)/.02); x[:sh.size]+=sh*.5
        for off,f in((.07,2093),(.19,2794)): b=bell(d-off,[f,f*2.01,f*3.02],[1,.5,.25],.3); x[int(off*SR):int(off*SR)+b.size]+=b*.7
        return x
    if kind=='boom':                      # impacto grave + estalo
        t=t_(.6); x=np.sin(2*np.pi*(130*t-95*t*t))*np.exp(-t/.16)*1.3+hp(rng.normal(0,1,t.size),20)*np.exp(-t/.035)*.5; return x
    if kind=='thud': t=t_(.3); x=np.sin(2*np.pi*(170*t-200*t*t))*np.exp(-t/.07)*1.2; x[:96]+=click()*.7; return x
    if kind=='whoosh': return sweep(.5,500,5200)*1.6
    if kind=='cut': return sweep(.2,1500,6000)*.9
    if kind=='zap': t=t_(.4); return (np.sign(np.sin(2*np.pi*(140+1400*t)*t))*.5+hp(rng.normal(0,1,t.size),5)*.5)*(.5+.5*np.sign(np.sin(2*np.pi*48*t)))*np.exp(-t/.14)*.8
    if kind=='alarm': t=t_(.7); g=((t%.175)<.09)*np.minimum(1,(.7-t)/.02); return (np.sin(2*np.pi*2350*t)+.4*np.sin(2*np.pi*4700*t))*g*.6
    if kind=='creak': t=t_(.45); return np.sign(np.sin(2*np.pi*(180+420*t)*t))*(np.sin(2*np.pi*27*t)>-.2)*np.sin(np.pi*t/.45)*.3+hp(rng.normal(0,1,t.size),10)*np.sin(np.pi*t/.45)*.1
    if kind=='motor': t=t_(1.8); return (np.sign(np.sin(2*np.pi*(60+25*t)*t))*.3+np.sin(2*np.pi*(180+75*t)*t)*.3+hp(rng.normal(0,1,t.size),12)*.12)*np.sin(np.pi*t/1.8)**.5*(.7+.3*np.sin(2*np.pi*14*t))
voz=load('work/voz_fit.wav'); dub=load('work/dub20.mp3'); mus=load('work/musica_original.m4a')   # mesma faixa do reel de referencia (nao vai para o git)
voz*=0.16/rms(voz[np.abs(voz)>.01])            # nivel de referencia da voz
dub*=0.17/rms(dub[np.abs(dub)>.01])
mix=np.zeros(N); v0=int((H+.12)*SR); mix[v0:v0+voz.size]+=voz[:N-v0]; dub=dub[:int(3.75*SR)]; d0=int(.15*SR); mix[d0:d0+dub.size]+=dub
mus=mus[int(10.5*SR):int(10.5*SR)+N]; mus=mus*(0.16/rms(mus))   # mesmo ponto de inicio do reel (10,5 s)
g=np.full(N,.11); h=int(H*SR); g[:h]=.50; g[int(3.65*SR):h]=np.linspace(.50,.85,h-int(3.65*SR)); k=int(.35*SR); g[h:h+k]=np.linspace(.85,.11,k)   # musica: cheia no gancho, baixa sob a voz
fo=int(1.2*SR); g[-fo:]*=np.linspace(1,0,fo); fi=int(.05*SR); g[:fi]*=np.linspace(0,1,fi); mix+=mus*g
fx=np.zeros(N)
def put(kind,t,gain=1.0):
    s=S(kind)*gain; i=int(t*SR); j=min(N,i+s.size)
    if i<N: fx[i:j]+=s[:j-i]
G={'pop': 2.7, 'tick': 1.0, 'click': 1.34, 'ding': 2.34, 'cash': 1.84, 'boom': 1.15, 'thud': 1.78, 'whoosh': 0.36, 'cut': 0.38, 'zap': 1.99, 'alarm': 3.27, 'creak': 2.79, 'motor': 1.58}   # ganho por efeito (pico alvo: estalos ~0,4; impactos ~0,6; voz ~0,7)
for e in json.load(open('sfx.json')): put(e['k'],H+e['t'],G[e['k']])
put('whoosh',H-.42,G['whoosh']*1.2); put('boom',H-.02,G['boom'])
np.save('work/fx.npy',fx*0.16*1.05)
mix+=np.tanh(fx*0.16*1.05/.7)*.7   # efeitos sobrepostos nao passam de 0,7                             # efeitos ~ metade do nivel da voz
mix=np.tanh(mix*1.9)/np.tanh(1.9)*.89           # limitador suave
w=wave.open('work/audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.repeat(mix[:,None],2,1)*32767).astype('<i2').tobytes()); w.close(); print('pico',np.abs(mix).max(),'dur',N/SR)
