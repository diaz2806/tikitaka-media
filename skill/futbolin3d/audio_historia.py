import sys,json,wave,subprocess;sys.path.insert(0,'../scripts')
import make_video as m,numpy as np
SR=m.SR;sh=json.load(open('shots.json'));SC=json.load(open('historias.json'))[sys.argv[1]]['scenes'];T=sum(d for _,d in sh);N=int(T*SR);v=np.zeros(N);x=np.zeros(N)
def put(b,s,t,g=1):
    a=int(t*SR);s=s[:N-a];b[a:a+len(s)]+=s*g
for i,(a,d) in enumerate(sh): put(v,m.load_wav(f'v{i}.wav'),a+.1)
rng=np.random.default_rng(3);tt=lambda d:np.arange(int(d*SR))/SR
def kick():
    t=tt(.22);return np.sin(2*np.pi*(150*np.exp(-t*22)+55)*t)*np.exp(-t*22)*.9+rng.standard_normal(len(t))*np.exp(-t*160)*.35
def net():
    t=tt(.5);n=rng.standard_normal(len(t));n=n-np.convolve(n,np.ones(12)/12,'same');return n*np.exp(-t*9)*.16*np.minimum(1,t*60)
def rush(d):
    t=tt(d);n=np.convolve(rng.standard_normal(len(t)),np.ones(22)/22,'same');return n*np.sin(np.pi*t/d)**2*.55
def crowd(d):
    t=tt(d);n=np.convolve(rng.standard_normal(len(t)),np.ones(60)/60,'same');return n*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)*2.2
for (a,d),s in zip(sh,SC):
    k=s['shot']
    if k.startswith('gol'): put(x,kick(),a+.02);put(x,rush(.9),a+.05,.6);put(x,net(),a+.95,1.6);put(x,crowd(d-1),a+1.0,.5)
    if k=='parada': put(x,kick(),a+.02);put(x,rush(.8),a+.05,.6);put(x,kick(),a+.85,.5)
    if k=='muro' and not s.get('quieto'): put(x,crowd(d),a,.7)
    if k in('copa','oro','tarjeta'): put(x,m._sfx('pop'),a+.1,.8)
mu=m.master(m.style_b(T),T);mu=np.pad(mu,(0,max(0,N-len(mu))))[:N]
e=np.convolve(np.abs(v),np.ones(int(.25*SR))/(.25*SR),'same');mix=v+x*.55+mu*.13*(1-.55*np.clip(e/.04,0,1));mix=mix/abs(mix).max()*.89
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close();r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True,errors='ignore').stderr;print(r.rsplit('I:',1)[1].split('LUFS')[0].strip(),T)
