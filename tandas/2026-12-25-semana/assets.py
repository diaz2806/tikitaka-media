from PIL import Image, ImageDraw
import math, random
S=3
def save(im,n): im.resize((im.width//S,im.height//S),Image.LANCZOS).save(n)
# servilleta con garabatos azules
W=520*S; im=Image.new('RGBA',(W,W)); d=ImageDraw.Draw(im)
d.polygon([(30*S,40*S),(490*S,20*S),(500*S,480*S),(20*S,500*S)],fill=(250,250,245),outline=(60,60,60),width=7*S)
d.line([(40*S,260*S),(490*S,250*S)],fill=(215,215,210),width=3*S); d.line([(260*S,30*S),(255*S,490*S)],fill=(215,215,210),width=3*S)
random.seed(4)
for row in range(8):
    y=(80+row*48)*S; x=60*S
    while x<440*S:
        w=random.randint(30,80)*S; pts=[(x+i*w/8, y+random.randint(-9,9)*S) for i in range(9)]
        d.line(pts,fill=(40,70,190),width=5*S); x+=w+18*S
d.line([(300*S,450*S),(340*S,420*S),(370*S,455*S),(420*S,415*S),(450*S,450*S)],fill=(40,70,190),width=6*S)
save(im,'servilleta.png')
# balón de playa
W=500*S; im=Image.new('RGBA',(W,W)); d=ImageDraw.Draw(im); c=W/2; r=230*S
cols=[(230,40,45),(255,255,255),(230,40,45),(255,255,255),(230,40,45),(255,255,255)]
for i,cl in enumerate(cols): d.pieslice([c-r,c-r,c+r,c+r],i*60-90,(i+1)*60-90,fill=cl)
d.ellipse([c-r,c-r,c+r,c+r],outline=(40,20,20),width=9*S); d.ellipse([c-40*S,c-40*S,c+40*S,c+40*S],fill=(250,210,40),outline=(40,20,20),width=6*S)
d.ellipse([c-150*S,c-170*S,c-80*S,c-110*S],fill=(255,255,255,140))
save(im,'balon_playa.png')
# copa genérica dorada
W=480*S; H=620*S; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im); g=(245,195,40); o=(110,70,0)
d.rounded_rectangle([110*S,520*S,370*S,600*S],radius=14*S,fill=(90,60,30),outline=(40,25,10),width=6*S)
d.polygon([(200*S,380*S),(280*S,380*S),(300*S,520*S),(180*S,520*S)],fill=g,outline=o,width=6*S)
d.chord([80*S,40*S,400*S,440*S],0,180,fill=g,outline=o,width=7*S); d.rectangle([80*S,40*S,400*S,240*S],fill=g); d.line([(80*S,40*S),(80*S,240*S)],fill=o,width=7*S); d.line([(400*S,40*S),(400*S,240*S)],fill=o,width=7*S); d.line([(80*S,40*S),(400*S,40*S)],fill=o,width=7*S)
for s in (-1,1):
    cx=240*S+s*190*S; d.arc([cx-70*S,90*S,cx+70*S,300*S],-90 if s>0 else 90, 90 if s>0 else 270,fill=o,width=18*S)
d.ellipse([150*S,90*S,210*S,200*S],fill=(255,240,170,160))
save(im,'trofeo.png')
# portería vista de lado con agujero en la red
W=640*S; H=480*S; im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
for x in range(80,600,28): d.line([(x*S,60*S),(x*S,440*S)],fill=(240,240,235),width=3*S)
for y in range(60,441,28): d.line([(80*S,y*S),(600*S,y*S)],fill=(240,240,235),width=3*S)
d.ellipse([300*S,250*S,380*S,330*S],fill=(0,0,0,0)); 
hole=Image.new('L',(W,H),0); ImageDraw.Draw(hole).ellipse([290*S,240*S,390*S,340*S],fill=255)
im.paste((0,0,0,0),(0,0),hole)
d=ImageDraw.Draw(im); d.ellipse([290*S,240*S,390*S,340*S],outline=(255,60,50),width=10*S)
d.line([(60*S,60*S),(60*S,445*S)],fill=(255,255,255),width=22*S); d.line([(60*S,55*S),(610*S,55*S)],fill=(255,255,255),width=18*S)
save(im,'red_agujero.png')
