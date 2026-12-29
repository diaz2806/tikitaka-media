import sys,json,wave,subprocess;sys.path.insert(0,'../scripts')
import make_video as m,numpy as np
SR=m.SR;sh=json.load(open('shots.json'));T=sum(d for _,d in sh);N=int(T*SR);v=np.zeros(N);x=np.zeros(N)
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
AL={'zurdo':'rosca','beckham':'vaselina','ronaldinho':'rasa','zidane':'mediavolea','cristiano':'sinrosca','rcarlos':'trivela','baggio':'colocado','ghiggia':'cruzado','ceni':'rosca'}
tr=AL.get(sys.argv[1],sys.argv[1]);pan=tr=='panenka';g=4 if pan else 5;tc=sh[g][0]+(1.45 if pan else 1.12)
if tr=='vaselina': [put(x,kick(),.1+k*.22,.25) for k in range(6)]
else: put(x,kick(),.02);put(x,rush(1.2 if pan else .9),.03)
if pan: [put(x,kick(),sh[1][0]+.12+k*.285,.4) for k in range(int(sh[1][1]/.285))];put(x,rush(.7),sh[2][0]+.25,.8)
else: put(x,rush(1.2),sh[1][0]+.2,.4);put(x,m._sfx('pop'),sh[2][0]+.25,.8)
if tr=='paradinha': [put(x,kick(),sh[1][0]+.12+k*.285,.4) for k in range(int(sh[1][1]*.5/.285))]
put(x,kick(),sh[3][0]+.98,.5 if tr in('panenka','vaselina') else 1)
if not pan: put(x,rush(sh[4][1]-.3),sh[4][0]+.15,.5)
put(x,rush(1.1),sh[g][0]+.1);put(x,net(),tc-.02,1.6);put(x,kick(),tc-.02,.35);put(x,kick(),tc+.5,.4)
mu=m.master(m.style_b(T),T);mu=np.pad(mu,(0,max(0,N-len(mu))))[:N]
e=np.convolve(np.abs(v),np.ones(int(.25*SR))/(.25*SR),'same');mix=v+x*.55+mu*.13*(1-.55*np.clip(e/.04,0,1));mix=mix/abs(mix).max()*.89
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close();r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True,errors='ignore').stderr;print(r.rsplit('I:',1)[1].split('LUFS')[0].strip(),T)
