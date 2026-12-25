#!/usr/bin/env python3
"""python3 voz_historia.py CLAVE  (las historias y sus frases están en historias.json)"""
import sys,json;sys.path.insert(0,'../scripts')
import make_video as m
o=[]
for i,s in enumerate(json.load(open('historias.json'))[sys.argv[1]]['scenes']):
    w=m.tts([{'t':t,'rate':r,'pitch':p} for t,r,p in s['voz']],f'v{i}.wav');d=len(m.load_wav(f'v{i}.wav'))/m.SR
    txt=' '.join(x[0] for x in s['voz']);print(i,round(d,2),txt)
    o.append({'w':w,'d':d,'txt':txt})
json.dump(o,open('voz.json','w'),default=float)
print('TOTAL',round(sum(x['d'] for x in o),1))
