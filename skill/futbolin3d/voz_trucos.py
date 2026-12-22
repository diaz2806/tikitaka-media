#!/usr/bin/env python3
"""python3 voz_trucos.py TRUCO  (los trucos y sus frases están en trucos.json)"""
import sys,json;sys.path.insert(0,'../scripts')
import make_video as m
o=[]
for i,s in enumerate(json.load(open('trucos.json'))[sys.argv[1]]):
    w=m.tts([{'t':t,'rate':r,'pitch':p} for t,r,p in s],f'v{i}.wav');d=len(m.load_wav(f'v{i}.wav'))/m.SR
    txt=' '.join(x[0] for x in s);n=len(txt.split());print(i,round(d,2),txt,'' if n==len(w) else f'OJO: {n} palabras y {len(w)} tiempos')
    o.append({'w':w,'d':d,'txt':txt})
json.dump(o,open('voz.json','w'),default=float)
