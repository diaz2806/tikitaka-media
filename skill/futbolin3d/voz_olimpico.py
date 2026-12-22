import sys,json;sys.path.insert(0,'../scripts')
import make_video as m,numpy as np
L=[[{'t':'Desde aquí no se puede marcar...','rate':2,'pitch':-10},{'t':'¿seguro?','rate':4,'pitch':25}],
[{'t':'Si eres diestro, ponte en la esquina izquierda.','rate':6,'pitch':5}],
[{'t':'Dale aquí: por fuera, y un poco por debajo.','rate':4,'pitch':5}],
[{'t':'Pégale con el interior, y con mucha rosca.','rate':4,'pitch':5}],
[{'t':'Sale hacia fuera... y el aire la mete hacia la portería.','rate':2,'pitch':5}],
[{'t':'Pasa a todos, ¡y para dentro!','rate':8,'pitch':30}],
[{'t':'Se llama gol olímpico, y vale.','rate':2,'pitch':8},{'t':'¿Has metido alguno?','rate':4,'pitch':24}]]
o=[]
for i,s in enumerate(L):
    w=m.tts(s,f'v{i}.wav');d=len(m.load_wav(f'v{i}.wav'))/m.SR;o.append({'w':w,'d':d});print(i,round(d,2),[(x[2],round(x[0],2)) for x in w])
json.dump(o,open('voz.json','w'))
