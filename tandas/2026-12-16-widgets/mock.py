import cairocffi as cairo, math, sys, os
F="Inter"
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def rgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def txt(c,s,x,y,size,color,bold=True,anchor='l',alpha=1):
    c.select_font_face(F,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e=c.text_extents(s)
    if anchor=='c': x-=e[4]/2
    elif anchor=='r': x-=e[4]
    c.set_source_rgba(*rgb(color),alpha); c.move_to(x,y); c.show_text(s); return e[4]
def shield(c,cx,cy,w,fill,stroke,letters,lc):
    h=w*1.2; c.new_path()
    c.move_to(cx-w/2,cy-h/2); c.line_to(cx+w/2,cy-h/2); c.line_to(cx+w/2,cy)
    c.curve_to(cx+w/2,cy+h*0.3,cx+w*0.2,cy+h*0.45,cx,cy+h/2)
    c.curve_to(cx-w*0.2,cy+h*0.45,cx-w/2,cy+h*0.3,cx-w/2,cy); c.close_path()
    c.set_source_rgb(*rgb(fill)); c.fill_preserve(); c.set_source_rgb(*rgb(stroke)); c.set_line_width(w*0.07); c.stroke()
    txt(c,letters,cx,cy+w*0.13,w*0.36,lc,anchor='c')

# ---------- widgets (medium iOS widget: 338x158 pt, drawn at scale) ----------
WW,WH=440,206
def widget(kind,scale=1.0):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(WW*scale),int(WH*scale)); c=cairo.Context(s); c.scale(scale,scale)
    rr(c,0,0,WW,WH,44)
    if kind=='rm':
        c.set_source_rgb(1,1,1); c.fill()
        shield(c,62,64,54,'#ffffff','#5b3c8c','RM','#5b3c8c')
        txt(c,'PRÓXIMO PARTIDO',104,48,17,'#8a8a8e')
        txt(c,'Real Ávila – Real Madrid',104,76,22,'#1c1c1e')
        txt(c,'Copa del Rey · Jue 17 · 21:00',104,102,17,'#5b3c8c',bold=False)
        for i,(n,l) in enumerate([('1','DÍA'),('03','HORAS'),('00','MIN')]):
            x=40+i*130
            rr(c,x,128,112,60,16); c.set_source_rgb(*rgb('#f2eef8')); c.fill()
            txt(c,n,x+56,166,30,'#5b3c8c',anchor='c'); txt(c,l,x+56,183,11,'#8a8a8e',anchor='c')
    elif kind=='fcb':
        g=cairo.LinearGradient(0,0,WW,WH); g.add_color_stop_rgb(0,*rgb('#1b2a6b')); g.add_color_stop_rgb(1,*rgb('#7a1534'))
        c.set_source(g); c.fill()
        shield(c,62,66,56,'#a50044','#edbb00','FCB','#ffffff')
        txt(c,'FC BARCELONA · LALIGA',104,46,16,'#f5d36a')
        txt(c,'1º',104,98,48,'#ffffff')
        txt(c,'48 pts',170,98,30,'#ffffff')
        txt(c,'+8 sobre el 2º',104,124,17,'#d9dcf0',bold=False)
        rr(c,24,146,WW-48,44,14); c.set_source_rgba(1,1,1,0.14); c.fill()
        txt(c,'Próximo: vs Real Sociedad · Sáb 21:00',WW/2,175,17,'#ffffff',anchor='c')
    elif kind=='porra':
        c.set_source_rgb(*rgb('#0f5132')); c.fill()
        txt(c,'PORRA · JORNADA 17',28,40,17,'#a7f3c4')
        rows=[('1','Dani','14'),('2','Lucía','12'),('3','Tú','11'),('4','Marcos','9')]
        for i,(p,n,pt) in enumerate(rows):
            y=72+i*30
            if n=='Tú': rr(c,18,y-22,236,30,10); c.set_source_rgba(1,1,1,0.16); c.fill()
            txt(c,p,30,y,18,'#a7f3c4'); txt(c,n,56,y,19,'#ffffff'); txt(c,pt+' pts',240,y,18,'#ffffff',anchor='r')
        rr(c,272,22,150,166,18); c.set_source_rgba(1,1,1,0.12); c.fill()
        txt(c,'TU PRONÓSTICO',347,50,12,'#a7f3c4',anchor='c')
        txt(c,'Barça',347,78,16,'#ffffff',bold=False,anchor='c'); txt(c,'2 - 1',347,118,34,'#ffffff',anchor='c')
        txt(c,'R. Sociedad',347,146,16,'#ffffff',bold=False,anchor='c'); txt(c,'Sáb 21:00',347,174,13,'#a7f3c4',anchor='c')
    return s

# ---------- phone ----------
PW,PH=540,1060
def phone(path,wkind=None,time='18:00'):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,PW,PH); c=cairo.Context(s)
    rr(c,0,0,PW,PH,82); c.set_source_rgb(*rgb('#16161a')); c.fill()
    rr(c,4,4,PW-8,PH-8,79); c.set_source_rgb(*rgb('#3a3a40')); c.set_line_width(3); c.stroke()
    sx,sy,sw,sh=22,22,PW-44,PH-44
    rr(c,sx,sy,sw,sh,62); c.save(); c.clip()
    g=cairo.LinearGradient(0,sy,0,sy+sh); g.add_color_stop_rgb(0,*rgb('#2b5876')); g.add_color_stop_rgb(1,*rgb('#4e4376'))
    c.set_source(g); c.paint()
    rr(c,PW/2-70,38,140,40,20); c.set_source_rgb(0,0,0); c.fill()
    txt(c,time,74,68,24,'#ffffff')
    for i in range(3): rr(c,PW-120+i*9,60-i*4,6,8+i*4,2); c.set_source_rgb(1,1,1); c.fill()
    rr(c,PW-84,52,38,18,5); c.set_source_rgb(1,1,1); c.set_line_width(2); c.stroke(); rr(c,PW-81,55,28,12,3); c.fill()
    # widget slot area y 110..(110+wh); widget drawn at scale k
    k=(sw-56)/WW; wy=112
    if wkind:
        ws=widget(wkind,k); c.set_source_surface(ws,sx+28,wy); c.paint()
    txt(c,'Claude',PW/2,wy+WH*k+24,15,'#ffffff',bold=False,anchor='c',alpha=0.85)
    cols=['#ff9f0a','#30d158','#0a84ff','#ff375f','#64d2ff','#bf5af2','#ffd60a','#ff6b3d','#5e5ce6','#32ade6','#ff453a','#66d4a6']
    icon=86; gap=(sw-4*icon)/5; y0=wy+WH*k+56
    for i in range(12):
        x=sx+gap+(i%4)*(icon+gap); y=y0+(i//4)*(icon+46)
        rr(c,x,y,icon,icon,22); c.set_source_rgb(*rgb(cols[i])); c.fill()
        rr(c,x+icon*0.3,y+icon*0.3,icon*0.4,icon*0.4,8); c.set_source_rgba(1,1,1,0.55); c.fill()
    dy=sy+sh-150; rr(c,sx+18,dy,sw-36,122,46); c.set_source_rgba(1,1,1,0.22); c.fill()
    for i,cc in enumerate(['#30d158','#0a84ff','#ffffff','#ff9f0a']):
        x=sx+18+(sw-36-4*icon)/5*(i+1)+i*icon; rr(c,x,dy+18,icon,icon,22); c.set_source_rgb(*rgb(cc)); c.fill()
    c.restore(); s.write_to_png(path)
    return (sx+28+WW*k/2, wy+WH*k/2, WH*k)   # widget center within phone + height

def chat(path,prompt_lines):
    w,h=920,500; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s)
    rr(c,0,0,w,h,48); c.set_source_rgb(*rgb('#f5f4ef')); c.fill()
    txt(c,'Claude',w/2,62,30,'#1c1c1e',anchor='c')
    c.set_source_rgb(*rgb('#e4e2da')); c.rectangle(0,88,w,2); c.fill()
    bh=48+len(prompt_lines)*46; rr(c,120,120,w-160,bh,32); c.set_source_rgb(*rgb('#e8e2d4')); c.fill()
    for i,l in enumerate(prompt_lines): txt(c,l,150,170+i*46,32,'#1c1c1e',bold=False)
    y=120+bh+60
    txt(c,'¡Hecho! Tu widget está listo.',50,y,32,'#1c1c1e',bold=False)
    rr(c,50,y+28,380,70,20); c.set_source_rgb(*rgb('#d97757')); c.fill()
    txt(c,'Añadir a inicio',240,y+75,30,'#ffffff',anchor='c')
    s.write_to_png(path)

if __name__=='__main__':
    out=sys.argv[1]; kind=sys.argv[2]; os.makedirs(out,exist_ok=True)
    phone(f'{out}/phone_vacio.png')
    info=phone(f'{out}/phone_widget.png',kind)
    widget(kind,2.0).write_to_png(f'{out}/widget_big.png')
    k=info[2]/WH; widget(kind,k).write_to_png(f'{out}/widget_slot.png')
    print(info)
