#!/usr/bin/env python3
"""Gol olímpico, versión curiosidad (por qué se llama así). Escribe voz.json con txt para olimpico.js."""
import sys,json;sys.path.insert(0,'../scripts')
import make_video as m
L=[[{'t':'Este gol se llama olímpico...','rate':2,'pitch':-10},{'t':'¿y sabes por qué?','rate':4,'pitch':25}],
[{'t':'Si eres diestro, ponte en la esquina izquierda.','rate':6,'pitch':5}],
[{'t':'Dale por fuera, y un poco por debajo.','rate':4,'pitch':5}],
[{'t':'Con el interior, y mucha rosca.','rate':4,'pitch':5}],
[{'t':'Sale hacia fuera... y se cierra.','rate':2,'pitch':5}],
[{'t':'¡Y para dentro!','rate':8,'pitch':30}],
[{'t':'El primero se lo metió Argentina a Uruguay, la campeona olímpica.','rate':4,'pitch':8},{'t':'¡De ahí el nombre!','rate':6,'pitch':24}]]
o=[]
for i,s in enumerate(L):
    w=m.tts(s,f'v{i}.wav');d=len(m.load_wav(f'v{i}.wav'))/m.SR;txt=' '.join(x['t'] for x in s)
    print(i,round(d,2),txt,'' if len(txt.split())==len(w) else f'OJO {len(txt.split())} vs {len(w)}');o.append({'w':w,'d':d,'txt':txt})
json.dump(o,open('voz.json','w'),default=float)
