from PIL import Image, ImageDraw
import math
S=4
def save(im,name): im.resize((im.width//S,im.height//S),Image.LANCZOS).save(name)
# árbol de Navidad
W,H=600*S,760*S; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
d.rectangle([W//2-50*S,620*S,W//2+50*S,740*S],fill=(120,72,40),outline=(40,25,15),width=8*S)
for i,(top,bot,half) in enumerate([(90,300,170),(200,450,230),(320,640,290)]):
    d.polygon([(W//2,top*S),(W//2-half*S,bot*S),(W//2+half*S,bot*S)],fill=(34,150,70),outline=(15,60,30),width=8*S)
import random; random.seed(3)
for x,y,c in [(250,280,(230,40,40)),(350,260,(250,200,30)),(220,420,(40,120,230)),(390,410,(230,40,40)),(300,360,(250,200,30)),(180,600,(250,200,30)),(300,560,(230,40,40)),(420,590,(40,120,230))]:
    d.ellipse([(x-22)*S,(y-22)*S,(x+22)*S,(y+22)*S],fill=c,outline=(30,30,30),width=5*S)
cx,cy,r=W//2,80*S,70*S
pts=[(cx+(r if k%2==0 else r*0.45)*math.sin(k*math.pi/5),cy-(r if k%2==0 else r*0.45)*math.cos(k*math.pi/5)) for k in range(10)]
d.polygon(pts,fill=(255,215,40),outline=(120,90,0),width=6*S); save(im,'arbol.png')
# copo de nieve
W=500*S; im=Image.new('RGBA',(W,W)); d=ImageDraw.Draw(im); c=W//2
for k in range(6):
    a=k*math.pi/3; x2,y2=c+200*S*math.cos(a),c+200*S*math.sin(a)
    d.line([c,c,x2,y2],fill=(255,255,255),width=22*S)
    for f in (0.55,0.8):
        mx,my=c+200*S*f*math.cos(a),c+200*S*f*math.sin(a)
        for s in (1,-1):
            b=a+s*math.pi/4; d.line([mx,my,mx+60*S*math.cos(b),my+60*S*math.sin(b)],fill=(255,255,255),width=16*S)
d.ellipse([c-40*S,c-40*S,c+40*S,c+40*S],fill=(255,255,255)); save(im,'copo.png')
