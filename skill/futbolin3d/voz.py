import sys,json;sys.path.insert(0,'../scripts')
import make_video as m,numpy as np
L=[[{'t':'Este balón va fuera...','rate':-4,'pitch':-10},{'t':'¿seguro?','rate':4,'pitch':25}],
[{'t':'Si eres diestro, dale aquí: a la derecha, y un poco por debajo.','rate':4,'pitch':5}],
[{'t':'El pie de apoyo, al lado del balón.','rate':4,'pitch':5}],
[{'t':'Pégale con el interior, y sin frenar la pierna.','rate':4,'pitch':5}],
[{'t':'El balón sale girando... y el aire lo empuja hacia dentro.','rate':2,'pitch':5}],
[{'t':'Rodea la barrera, ¡y a la escuadra!','rate':8,'pitch':30}],
[{'t':'Guárdalo, pruébalo...','rate':2,'pitch':10},{'t':'y dime cuántas metes.','rate':4,'pitch':22}]]
o=[]
for i,s in enumerate(L):
    w=m.tts(s,f'v{i}.wav');d=len(m.load_wav(f'v{i}.wav'))/m.SR;o.append({'w':w,'d':d});print(i,round(d,2),[(x[2],round(x[0],2)) for x in w])
json.dump(o,open('voz.json','w'))
