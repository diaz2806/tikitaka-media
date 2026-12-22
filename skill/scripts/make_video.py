#!/usr/bin/env python3
"""Motor de vídeos verticales (1080x1920, 30 fps) con la mascota balón.

Uso:
    python3 make_video.py spec.json salida.mp4 [--stills]

--stills  solo guarda un fotograma por escena (stills/) para revisar sin renderizar.
Las rutas relativas del spec se resuelven desde la carpeta del spec.
Ver SKILL.md para el formato del spec.
"""
import sys, os, json, math, random, subprocess, wave, shutil
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from music import style_a, style_b, master, SR

W, H, FPS = 1080, 1920, 30
FT = os.path.join(ROOT, 'assets/fonts/LuckiestGuy-Regular.ttf')
MASCOT_DIR = os.path.join(ROOT, 'assets/mascot')

COLORS = {'white': (255,255,255), 'yellow': (255,215,40), 'red': (220,30,40), 'blue': (40,90,220),
          'green': (40,160,60), 'black': (20,20,20), 'orange': (250,140,20)}
def col(c): return tuple(c) if isinstance(c, (list, tuple)) else COLORS.get(c, (255,255,255))

PAL = {'green': ((18,110,40),(70,170,60)), 'blue': ((18,40,120),(50,100,200)),
       'orange': ((190,70,10),(250,150,30)), 'purple': ((60,20,120),(130,60,200)),
       'red': ((140,15,25),(220,60,50))}

def ease_back(x):
    x = max(0, min(1, x)); c1, c3 = 1.70158, 2.70158
    return 1 + c3*(x-1)**3 + c1*(x-1)**2
def ease_out(x):
    x = max(0, min(1, x)); return 1-(1-x)**3
def font(s): return ImageFont.truetype(FT, s)

_cache = {}
def cached(key, fn):
    if key not in _cache: _cache[key] = fn()
    return _cache[key]

# ---------------- fondo ----------------
def rays_img(pal):
    def mk():
        D = 2400; dark, light = PAL[pal]
        im = Image.new('RGB', (D, D), dark); d = ImageDraw.Draw(im); c = D/2; n = 24
        for i in range(0, n, 2):
            a0, a1 = 2*math.pi*i/n, 2*math.pi*(i+1)/n
            d.polygon([(c,c),(c+D*math.cos(a0),c+D*math.sin(a0)),(c+D*math.cos(a1),c+D*math.sin(a1))], fill=light)
        a = np.array(im); yy, xx = np.mgrid[0:D, 0:D]
        r = np.sqrt((xx-c)**2+(yy-c)**2)/(D/2)
        k = np.clip(1.25-0.75*r, 0.35, 1.2)[..., None]
        return np.clip(a*k, 0, 255).astype(np.uint8)
    return cached(('rays', pal), mk)
def bg(pal, t, cy=900):
    a = rays_img(pal); D = a.shape[0]
    M = cv2.getRotationMatrix2D((D/2, D/2), t*6, 1.0)
    M[0,2] += W/2 - D/2; M[1,2] += cy - D/2
    return Image.fromarray(cv2.warpAffine(a, M, (W, H))).convert('RGBA')

# ---------------- piezas ----------------
def text_block(txt, size, fill, fill2=None, maxw=980, shadow=(160,20,30), stroke=10):
    def mk():
        f = font(size); lines = []
        for para in txt.split('\n'):
            cur = ''
            for w_ in para.split():
                test = (cur+' '+w_).strip()
                if f.getlength(test) + 2*stroke > maxw and cur: lines.append(cur); cur = w_
                else: cur = test
            lines.append(cur)
        lh = int(size*1.05)
        bw = int(max(f.getlength(l) for l in lines)) + 4*stroke + 20
        bh = lh*len(lines) + 4*stroke + 30
        im = Image.new('RGBA', (bw, bh)); d = ImageDraw.Draw(im)
        for i, l in enumerate(lines):
            x = (bw - f.getlength(l))/2; y = 2*stroke + i*lh
            c = fill if (fill2 is None or i % 2 == 0) else fill2
            if shadow: d.text((x+7, y+9), l, font=f, fill=shadow, stroke_width=stroke, stroke_fill=shadow)
            d.text((x, y), l, font=f, fill=c, stroke_width=stroke, stroke_fill=(15,15,15))
        return im
    return cached(('txt', txt, size, fill, fill2, maxw, shadow, stroke), mk)

def paste_scaled(canvas, im, cx, cy, s, rot=0, alpha=1.0):
    if s <= 0.01 or alpha <= 0: return
    t = im.resize((max(1,int(im.width*s)), max(1,int(im.height*s))), Image.BILINEAR)
    if rot: t = t.rotate(rot, resample=Image.BILINEAR, expand=True)
    if alpha < 1: t.putalpha(t.getchannel('A').point(lambda v: int(v*alpha)))
    canvas.alpha_composite(t, (int(cx - t.width/2), int(cy - t.height/2)))

def pop(canvas, im, cx, cy, t, t0, dur=0.35, rot=0):
    if t >= t0: paste_scaled(canvas, im, cx, cy, ease_back((t-t0)/dur), rot)

def pill(txt, size, bgc, fg):
    def mk():
        f = font(size); pw, ph = int(f.getlength(txt) + size*1.4), int(size*1.6)
        im = Image.new('RGBA', (pw+16, ph+20)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((8, 14, pw+8, ph+14), radius=ph//3, fill=(20,20,20))
        d.rounded_rectangle((4, 4, pw+4, ph+4), radius=ph//3, fill=bgc, outline=(255,255,255), width=6)
        d.text((4+pw/2, 4+ph/2+size*0.06), txt, font=f, fill=fg, anchor='mm')
        return im
    return cached(('pill', txt, size, bgc, fg), mk)

def badge(txt, size=170, c=(255,200,30)):
    def mk():
        r = int(size*1.25); im = Image.new('RGBA', (2*r+40, 2*r+40)); d = ImageDraw.Draw(im); cc = r+20
        d.ellipse((cc-r+10, cc-r+16, cc+r+10, cc+r+16), fill=(20,20,20))
        d.ellipse((cc-r, cc-r, cc+r, cc+r), fill=c, outline=(20,20,20), width=12)
        d.ellipse((cc-r+28, cc-r+28, cc+r-28, cc+r-28), outline=(255,235,140), width=8)
        d.text((cc, cc+size*0.08), txt, font=font(size), fill=(255,255,255), anchor='mm', stroke_width=9, stroke_fill=(20,20,20))
        return im
    return cached(('badge', txt, size, c), mk)

def player_icon(c, size=78):
    def mk():
        s = size; im = Image.new('RGBA', (s, int(s*1.5))); d = ImageDraw.Draw(im)
        d.ellipse((s*0.3, 0, s*0.7, s*0.4), fill=(240,200,160), outline=(20,20,20), width=4)
        d.rounded_rectangle((s*0.12, s*0.42, s*0.88, s*1.1), radius=int(s*0.15), fill=c, outline=(20,20,20), width=4)
        d.rectangle((s*0.25, s*1.1, s*0.75, s*1.45), fill=(255,255,255), outline=(20,20,20), width=4)
        return im
    return cached(('pl', c, size), mk)

def cutout(path):
    """Quita el fondo blanco/gris claro conectado al borde (para imágenes de Gemini)."""
    a = np.array(Image.open(path).convert('RGB')); g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)
    bright = (g > 225).astype(np.uint8)
    n, lab = cv2.connectedComponents(bright, connectivity=4)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
    alpha = np.where(np.isin(lab, list(border)), 0, 255).astype(np.uint8)
    im = Image.fromarray(np.dstack([a, cv2.GaussianBlur(alpha, (3,3), 0)]), 'RGBA')
    return im.crop(im.getbbox())

def load_img(path, do_cut):
    def mk():
        im = cutout(path) if do_cut else Image.open(path).convert('RGBA')
        return im.crop(im.getbbox()) if im.getbbox() else im
    return cached(('img', path, do_cut), mk)

def draw_mascot(canvas, e, t):
    m = cached(('m', e['pose']), lambda: Image.open(os.path.join(MASCOT_DIR, e['pose']+'.png')).convert('RGBA'))
    if e.get('flip'): m = cached(('mf', e['pose']), lambda: m.transpose(Image.FLIP_LEFT_RIGHT))
    t0 = e.get('t', 0.2); h = e.get('h', 500); base = e.get('y', 1850)
    if e.get('enter') == 'run':
        k = 1.0 if t >= t0 else 0; cx = -300 + ease_out((t-t0)/1.2)*(e.get('x', 540)+300)
    else:
        k = ease_back((t-t0)/0.4) if t >= t0 else 0; cx = e.get('x', 540)
    s = h/m.height*k*(1+0.015*math.sin(t*5+1))
    if s <= 0.01: return
    w, hh = int(m.width*s), int(m.height*s)
    sh = Image.new('RGBA', (int(w*0.8), 60)); ImageDraw.Draw(sh).ellipse((0,0,sh.width-1,59), fill=(0,0,0,90))
    canvas.alpha_composite(sh, (int(cx-sh.width/2), int(base-30)))
    canvas.alpha_composite(m.resize((w, hh), Image.BILINEAR), (int(cx-w/2), int(base - hh + math.sin(t*5)*10 - 10)))

def draw_caption(canvas, e, t):
    t0 = e.get('t', 0.9)
    if t < t0: return
    im = text_block(e['text'].upper(), e.get('size', 62), (255,255,255), shadow=None, stroke=7, maxw=960)
    a = ease_out((t-t0)/0.3); pad = 30
    box = cached(('capbox', e['text'], e.get('size', 62)), lambda: _capbox(im, pad))
    paste_scaled(canvas, box, W/2, e.get('y', 1100) + (1-a)*60, 1.0, alpha=a)
def _capbox(im, pad):
    box = Image.new('RGBA', (im.width+2*pad, im.height+pad))
    ImageDraw.Draw(box).rounded_rectangle((0,0,box.width-1,box.height-1), radius=34, fill=(10,10,25,190))
    box.alpha_composite(im, (pad, pad//2)); return box

def _bezier(pts, n=120):
    pts = np.array(pts, float); out = []
    for u in np.linspace(0, 1, n):
        q = pts.copy()
        while len(q) > 1: q = (1-u)*q[:-1] + u*q[1:]
        out.append(q[0])
    return np.array(out)

def draw_path(fr, e, t):
    """Trayectoria animada (curva de Bézier) que se dibuja poco a poco con un balón en la punta.
    Campos: points [[x,y],...] (2-4 puntos), t, dur, color, width, ball (true)."""
    t0 = e.get('t', 0); d = e.get('dur', 1.4)
    if t < t0: return
    k = ease_out((t - t0)/d) if e.get('ease', True) else min(1, (t-t0)/d)
    P = _bezier(e['points']); n = max(2, int(len(P)*k))
    d_ = ImageDraw.Draw(fr)
    c = col(e.get('color', 'yellow')); w = e.get('width', 14)
    pts = [tuple(p) for p in P[:n]]
    d_.line(pts, fill=(20,20,20), width=w+10, joint='curve')
    if e.get('dashed'):
        for i in range(0, len(pts)-1, 2): d_.line(pts[i:i+2], fill=c, width=w)
    else:
        d_.line(pts, fill=c, width=w, joint='curve')
    if e.get('ball', True):
        x, y = pts[-1]; r = e.get('ball_r', 30)
        d_.ellipse((x-r, y-r, x+r, y+r), fill=(255,255,255), outline=(20,20,20), width=6)
        d_.regular_polygon((x, y, r*0.42), 5, rotation=(t*400) % 360, fill=(20,20,20))


# ---------- Diagramas: campo desde arriba, bota y cabeza ----------
def _pitch_base(w, h, goal):
    S = 2; im = Image.new('RGBA', (w*S, h*S)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w*S-1, h*S-1), radius=40*S, fill=(30,125,50), outline=(255,255,255), width=8*S)
    for i in range(0, h*S, 120*S):
        d.rectangle((14*S, i+14*S, w*S-14*S, min(h*S-14*S, i+74*S)), fill=(40,140,60))
    lw = 6*S; m = 30*S
    d.rectangle((m, m, w*S-m, h*S-m), outline=(255,255,255), width=lw)
    if goal:
        bw, bh = int(w*S*0.62), int(h*S*0.26); x0 = (w*S-bw)//2
        d.rectangle((x0, m, x0+bw, m+bh), outline=(255,255,255), width=lw)
        sw, sh = int(w*S*0.3), int(h*S*0.09); x1 = (w*S-sw)//2
        d.rectangle((x1, m, x1+sw, m+sh), outline=(255,255,255), width=lw)
        gw = int(w*S*0.2); d.rectangle(((w*S-gw)//2, m-22*S, (w*S+gw)//2, m), fill=(255,255,255))
        d.ellipse((w*S//2-8*S, m+int(h*S*0.18)-8*S, w*S//2+8*S, m+int(h*S*0.18)+8*S), fill=(255,255,255))
    else:
        d.line((m, h*S//2, w*S-m, h*S//2), fill=(255,255,255), width=lw)
        r = int(w*S*0.14); d.ellipse((w*S//2-r, h*S//2-r, w*S//2+r, h*S//2+r), outline=(255,255,255), width=lw)
    return im.resize((w, h), Image.LANCZOS)

TEAM = {'a': ((240,200,30),(20,20,20)), 'b': ((220,40,50),(255,255,255)), 'gk': ((60,200,230),(20,20,20))}
def _lerp_pt(p, e, t, W_, H_, x0, y0):
    """Posición de un elemento del campo: from p['x'],p['y'] a p['to'] entre p['move_t'] y +move_dur."""
    x, y = p['x'], p['y']
    if 'to' in p:
        k = ease_out(min(1, max(0, (t - p.get('move_t', 1.0)) / p.get('move_dur', 0.8))))
        x, y = x + (p['to'][0]-x)*k, y + (p['to'][1]-y)*k
    return x0 + x*W_, y0 + y*H_

def draw_pitch(fr, e, t):
    """Campo desde arriba. Campos: x,y (centro), w,h, goal (true = media parte con portería arriba),
    players [{x,y (0-1), team a|b|gk, label, t, to:[x,y], move_t, move_dur}],
    ball {x,y,to,move_t,move_dur}, arrows [{points:[[x,y]..] (0-1), t, dur, color, dashed}],
    zone {x,y,r (0-1), t, color}: círculo que parpadea (espacio libre)."""
    t0 = e.get('t', 0)
    if t < t0: return
    w, h = e.get('w', 900), e.get('h', 900)
    base = cached(('pitch', w, h, e.get('goal', True)), lambda: _pitch_base(w, h, e.get('goal', True)))
    a = ease_out((t-t0)/0.3); cx, cy = e.get('x', W/2), e.get('y', 900)
    paste_scaled(fr, base, cx, cy + (1-a)*60, 1.0, alpha=a)
    x0, y0 = cx - w/2, cy - h/2; d = ImageDraw.Draw(fr)
    z = e.get('zone')
    if z and t >= z.get('t', 0):
        ov = Image.new('RGBA', fr.size if fr.mode == 'RGBA' else (W, H)); od = ImageDraw.Draw(ov)
        zx, zy = x0 + z['x']*w, y0 + z['y']*h; r = z.get('r', 0.12)*w*(1 + 0.06*math.sin(t*8))
        od.ellipse((zx-r, zy-r, zx+r, zy+r), fill=col(z.get('color', 'yellow')) + (90,), outline=col(z.get('color', 'yellow')) + (255,), width=8)
        fr.paste(ov, (0, 0), ov)
    for ar in e.get('arrows', []):
        pts = [[x0 + p[0]*w, y0 + p[1]*h] for p in ar['points']]
        draw_path(fr, dict(points=pts, t=ar.get('t', 0.5), dur=ar.get('dur', 0.9), color=ar.get('color', 'yellow'),
                           width=ar.get('width', 12), dashed=ar.get('dashed', False), ball=False), t)
        if t >= ar.get('t', 0.5) + 0.05:
            P = _bezier(pts); k = ease_out(min(1, (t - ar.get('t', 0.5))/ar.get('dur', 0.9))); i = max(1, int(len(P)*k)-1)
            (xa, ya), (xb, yb) = P[max(0, i-6)], P[i]; ang = math.atan2(yb-ya, xb-xa); L = 34
            tri = [(xb + 10*math.cos(ang), yb + 10*math.sin(ang)),
                   (xb - L*math.cos(ang-0.5), yb - L*math.sin(ang-0.5)), (xb - L*math.cos(ang+0.5), yb - L*math.sin(ang+0.5))]
            d.polygon(tri, fill=col(ar.get('color', 'yellow')), outline=(20,20,20))
    for p in e.get('players', []):
        if t < p.get('t', 0.2): continue
        k = ease_back(min(1, (t - p.get('t', 0.2))/0.3)); px, py = _lerp_pt(p, e, t, w, h, x0, y0)
        fill, ink = TEAM.get(p.get('team', 'a')); r = e.get('pr', 44)*k
        d.ellipse((px-r, py-r+6, px+r, py+r+6), fill=(0,0,0,90) if fr.mode == 'RGBA' else (20,60,30))
        d.ellipse((px-r, py-r, px+r, py+r), fill=fill, outline=(20,20,20), width=6)
        if p.get('label') and k > 0.9:
            f = font(34); tw = d.textlength(p['label'], font=f)
            d.text((px - tw/2, py - 19), p['label'], font=f, fill=ink)
    b = e.get('ball')
    if b and t >= b.get('t', 0.2):
        bx, by = _lerp_pt(b, e, t, w, h, x0, y0); r = 26
        d.ellipse((bx-r, by-r, bx+r, by+r), fill=(255,255,255), outline=(20,20,20), width=5)
        d.regular_polygon((bx, by, r*0.42), 5, rotation=(t*400) % 360, fill=(20,20,20))

def _boot_base(s):
    S = 3; w, h = int(300*s), int(760*s); im = Image.new('RGBA', (w*S, h*S)); d = ImageDraw.Draw(im)
    # bota vista desde arriba (pie derecho): puntera arriba
    d.rounded_rectangle((20*S, 20*S, (w-20)*S, (h-20)*S), radius=int(140*s*S), fill=(30,30,40), outline=(10,10,15), width=10*S)
    d.ellipse((30*S, 30*S, (w-30)*S, int(300*s)*S), fill=(45,45,60))
    for i in range(6):
        yy = int((300 + i*52)*s)*S
        d.line((int(95*s)*S, yy, int(205*s)*S, yy + int(18*s)*S), fill=(240,240,240), width=int(12*s)*S)
    d.rounded_rectangle((int(70*s)*S, int(620*s)*S, int(230*s)*S, (h-40)*S), radius=40*S, fill=(220,40,50))
    return im.resize((w, h), Image.LANCZOS)

BOOT_ZONES = {  # rectángulos relativos (x0,y0,x1,y1) sobre la bota de 300x760
    'interior': (0.0, 0.30, 0.38, 0.72), 'empeine': (0.22, 0.36, 0.78, 0.72),
    'punta': (0.1, 0.0, 0.9, 0.22), 'exterior': (0.62, 0.28, 1.0, 0.70)}
def draw_boot(fr, e, t):
    """Bota vista desde arriba con una zona que brilla. Campos: x,y,scale,zone (interior|empeine|punta|exterior), t, label."""
    t0 = e.get('t', 0)
    if t < t0: return
    s = e.get('scale', 1.0); base = cached(('boot', s), lambda: _boot_base(s))
    im = base.copy(); zx0, zy0, zx1, zy1 = BOOT_ZONES[e.get('zone', 'interior')]
    if t >= t0 + 0.35:
        ov = Image.new('RGBA', im.size); od = ImageDraw.Draw(ov); al = int(150 + 90*math.sin((t-t0)*7))
        od.rounded_rectangle((zx0*im.width, zy0*im.height, zx1*im.width, zy1*im.height), radius=50,
                             fill=(255,215,40,al), outline=(255,255,255,255), width=8)
        im.alpha_composite(ov)
    rot = e.get('rot', 0)
    pop(fr, im, e.get('x', W/2), e.get('y', 760), t, t0, rot=rot)

def _head_base(s):
    S = 3; w = int(520*s); im = Image.new('RGBA', (w*S, w*S)); d = ImageDraw.Draw(im); c = w*S//2; r = int(220*s)*S
    d.ellipse((c-r, c-r, c+r, c+r), fill=(240,190,150), outline=(60,30,20), width=10*S)
    d.chord((c-r, c-r, c+r, c+r), 180, 320, fill=(70,40,25))
    d.ellipse((c+int(90*s)*S, c-int(10*s)*S, c+int(130*s)*S, c+int(40*s)*S), fill=(30,30,30))
    d.ellipse((c+int(200*s)*S, c+int(20*s)*S, c+int(250*s)*S, c+int(80*s)*S), fill=(225,170,130), outline=(60,30,20), width=6*S)
    return im.resize((w, w), Image.LANCZOS)
def draw_head(fr, e, t):
    """Cabeza de perfil mirando a la derecha con la frente marcada. Campos: x,y,scale,t."""
    t0 = e.get('t', 0)
    if t < t0: return
    s = e.get('scale', 1.0); base = cached(('head', s), lambda: _head_base(s)); im = base.copy()
    if t >= t0 + 0.35:
        ov = Image.new('RGBA', im.size); od = ImageDraw.Draw(ov); c = im.width/2; r = 220*s
        al = int(150 + 90*math.sin((t-t0)*7))
        od.arc((c-r-6, c-r-6, c+r+6, c+r+6), 290, 345, fill=(255,215,40,al), width=int(60*s))
        im.alpha_composite(ov)
    pop(fr, im, e.get('x', W/2), e.get('y', 760), t, t0)

def draw_element(fr, e, t, base_dir):
    ty = e['type']; t0 = e.get('t', 0)
    wob = math.sin(t*3)*e.get('wobble', 0)
    if ty == 'title':
        im = text_block(e['text'], e.get('size', 130), col(e.get('color', 'yellow')),
                        col(e['color2']) if 'color2' in e else None, maxw=e.get('maxw', 1000))
        pop(fr, im, e.get('x', W/2), e.get('y', 230), t, t0, rot=wob)
    elif ty == 'badge':
        pop(fr, badge(e['text'], e.get('size', 170)), e.get('x', W/2), e.get('y', 640), t, t0, rot=wob or math.sin(t*3)*4)
    elif ty == 'caption':
        draw_caption(fr, e, t)
    elif ty == 'pill':
        bgc = col(e.get('bg', 'red')); fg = col(e.get('fg', 'black' if e.get('bg') == 'yellow' else 'white'))
        pop(fr, pill(e['text'], e.get('size', 54), bgc, fg), e.get('x', W/2), e.get('y', 560), t, t0)
    elif ty == 'image':
        im = load_img(os.path.join(base_dir, e['path']), e.get('cutout', False))
        im = cached(('imgh', e['path'], e.get('h')), lambda: im.resize((int(im.width*e.get('h', im.height)/im.height), e.get('h', im.height)), Image.LANCZOS))
        pop(fr, im, e.get('x', W/2), e.get('y', 640), t, t0, rot=wob)
    elif ty == 'icons':
        random.seed(e.get('seed', 4)); cols = [col(c) for c in e.get('colors', ['red', 'blue'])]
        n, nc = e.get('count', 40), e.get('cols', 10); sp = e.get('spacing', 100)
        x0 = W/2 - (nc-1)*sp/2
        for i in range(n):
            x = x0 + (i % nc)*sp + random.randint(-15, 15); y = e.get('y', 470) + (i//nc)*150 + random.randint(-15, 15)
            pop(fr, player_icon(cols[(i//nc) % len(cols)]), x, y, t, t0 + i*e.get('stagger', 0.045), dur=0.25)
    elif ty == 'mascot':
        draw_mascot(fr, e, t)
    elif ty == 'path':
        draw_path(fr, e, t)
    elif ty == 'pitch':
        draw_pitch(fr, e, t)
    elif ty == 'boot':
        draw_boot(fr, e, t)
    elif ty == 'head':
        draw_head(fr, e, t)

# ---------------- zona segura ----------------
# TikTok e Instagram tapan con sus botones y textos el 13 % de arriba, el 22 % de abajo y el 17 % de la derecha.
# El margen de arriba cuenta con el zoom de cámara (4,5 %), que empuja los títulos hacia fuera.
SAFE_TOP, SAFE_BOTTOM, SAFE_SUB_W = 285, 1498, 700
FACE = 0.62        # la cara y las manos de Tikitaka ocupan el 62 % de arriba; las piernas sí pueden quedar tapadas

def _half(e, base_dir):
    """Mitad de la altura de un elemento, para saber dónde empieza y acaba."""
    ty = e['type']
    if ty == 'title': return text_block(e['text'], e.get('size', 130), col('yellow'), maxw=e.get('maxw', 1000)).height/2
    if ty == 'badge': return e.get('size', 170)*1.25 + 20
    if ty == 'pill': return e.get('size', 54)*0.8 + 10
    if ty == 'pitch': return e.get('h', 820)/2
    if ty in ('boot', 'head'): return 330*e.get('scale', 1)
    if ty == 'image': return e['h']/2 if 'h' in e else load_img(os.path.join(base_dir, e['path']), e.get('cutout', False)).height/2
    return 60

def _y(e): return e.get('y', {'title': 230, 'badge': 640, 'pill': 560, 'image': 640, 'icons': 470, 'pitch': 830, 'boot': 800, 'head': 800, 'caption': 1100}.get(e['type'], 640))
def _bottom(e, base_dir):
    if e['type'] == 'icons': return _y(e) + ((e.get('count', 40)-1)//e.get('cols', 10))*150 + 75
    return _y(e) + _half(e, base_dir)

def safe_layout(scene, base_dir):
    """Recoloca la escena para que nada importante quede bajo los botones de la app. "safe": false en la escena lo desactiva."""
    if scene.get('safe') is False or 'cover' in scene or 'autocover' in scene: return scene
    sc = json.loads(json.dumps(scene))
    if 'hook' in sc:
        img = sc.get('image')
        if img: sc['size'] = min(sc.get('size', 140), 115); sc['image_h'] = min(sc.get('image_h', 420), 340)
        half = text_block(sc['hook'].upper(), sc.get('size', 140), col('white'), maxw=1000).height/2
        sc['text_y'] = max(sc.get('text_y', 360), SAFE_TOP + half)
        low = sc['text_y'] + half
        if img:
            sc['image_y'] = low - 10 + sc['image_h']/2; low = sc['image_y'] + sc['image_h']/2
        h = min(sc.get('mascot_h', 640), max(300, (SAFE_BOTTOM - low - 150)/FACE))
        sc['mascot_h'] = int(h); sc['_base'] = SAFE_BOTTOM + (1-FACE)*h
        sc['sub_y'] = (low + SAFE_BOTTOM - FACE*h)/2 if SAFE_BOTTOM - FACE*h - low < 260 else SAFE_BOTTOM - FACE*h - 85
        return sc
    els = sc.get('elements', [])
    titles = [e for e in els if e['type'] == 'title' and _y(e) < 600]
    rest = [e for e in els if e not in titles and e['type'] not in ('mascot', 'path')]
    if titles:
        low = 0
        for e in titles:
            h = _half(e, base_dir); e['y'] = max(_y(e), SAFE_TOP + h); low = max(low, e['y'] + h)
        tops = [_y(e) - (75 if e['type'] == 'icons' else _half(e, base_dir)) for e in rest]
        move = max(0, low + 5 - min(tops)) if tops else 0
        for e in rest: e['y'] = _y(e) + move
        for e in els:
            if e['type'] == 'path': e['points'] = [[x, y+move] for x, y in e['points']]
    low = max([_bottom(e, base_dir) for e in rest + titles] or [SAFE_TOP])
    mascots = [e for e in els if e['type'] == 'mascot']
    big = [m for m in mascots if 300 < m.get('x', 540) < 780]
    for m in mascots:
        h = m.get('h', 500)
        if m in big: h = min(h, max(260, (SAFE_BOTTOM - low - 150)/FACE))
        m['h'] = int(h); m['y'] = min(m.get('y', 1850), SAFE_BOTTOM + (1-FACE)*h)
    want = sc.get('sub_y', max([1290] + [_bottom(e, base_dir) + 90 for e in rest if e['type'] in ('pitch', 'boot', 'head', 'image')]))
    if mascots: want = min(want, min(m['y'] - m['h'] for m in mascots) - 75)
    sc['sub_y'] = min(max(want, min(low + 80, SAFE_BOTTOM - 75)), SAFE_BOTTOM - 75)
    return sc

def hook(scene, t, base_dir):
    """Arranque viral: desde el fotograma 0 hay texto enorme, Tikitaka y movimiento (sin portada quieta ni flash)."""
    fr = bg(scene.get('bg', 'red'), t*3)               # rayos girando rápido
    txt = text_block(scene['hook'].upper(), scene.get('size', 140), col('white'), col('yellow'), maxw=1000)
    shake = math.sin(t*38)*6*max(0, 1-t/0.6)            # sacudida al principio
    paste_scaled(fr, txt, W/2 + shake, scene.get('text_y', 360), 0.92 + 0.08*ease_back(t/0.25) + 0.02*math.sin(t*6))
    if scene.get('image'):
        im = load_img(os.path.join(base_dir, scene['image']), scene.get('cutout', False))
        h = scene.get('image_h', 420)
        im = cached(('hookimg', scene['image'], h), lambda: im.resize((int(im.width*h/im.height), h), Image.LANCZOS))
        paste_scaled(fr, im, scene.get('image_x', 540), scene.get('image_y', 860), 0.85 + 0.15*ease_back(t/0.3), rot=math.sin(t*5)*5)
    m = cached(('m', scene.get('pose', 'shock')), lambda: Image.open(os.path.join(MASCOT_DIR, scene.get('pose', 'shock')+'.png')).convert('RGBA'))
    hh = scene.get('mascot_h', 640); k = ease_out(t/0.35)
    mm = m.resize((int(m.width*hh/m.height), hh), Image.BILINEAR)
    fr.alpha_composite(mm, (int(scene.get('mascot_x', 540) - mm.width/2), int(scene.get('_base', 1900) - hh*k + math.sin(t*7)*12)))
    return camera(fr, t*2, 6)

def autocover(scene, t):
    """Portada automática sin Gemini: pregunta enorme + Tikitaka señalando + etiqueta."""
    fr = bg(scene.get('bg', 'green'), t)
    title = scene['autocover']
    im = text_block(title.upper(), scene.get('size', 150), col('white'), col('yellow'), maxw=1000)
    paste_scaled(fr, im, W/2, 420 + im.height*0.0, 1.0 + 0.03*math.sin(t*4))
    if scene.get('badge'):
        paste_scaled(fr, badge(scene['badge'], 150), 820, 1010, 1.0, rot=math.sin(t*3)*5)
    draw_mascot(fr, {'pose': scene.get('pose', 'point'), 'x': 330, 'y': 1800, 'h': 640, 't': -1, 'flip': True}, t)
    paste_scaled(fr, pill('¿LO SABÍAS?', 62, col('red'), col('white')), 800, 1560, 1.0)
    paste_scaled(fr, text_block('@TIKITAKADATOS', 46, col('white'), shadow=None, stroke=6), W/2, 1850, 1.0)
    if t < 0.12: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255,255,255,255)), 1-t/0.12)
    return fr

def draw_words(fr, scene, t):
    """Subtítulos palabra a palabra, grandes y centrados (como las cuentas virales)."""
    ws = scene.get('_words') or []
    cur = [w for w in ws if w[0] <= t < max(w[1], w[0]+0.18) + 0.08]
    if not cur: return
    w0, w1, txt = cur[-1]
    im = text_block(txt.upper().strip('.,;:'), scene.get('sub_size', 118), (255,255,255), shadow=(20,20,20), stroke=12, maxw=1000)
    k = ease_back((t - w0)/0.12)
    sy = scene.get('sub_y')
    if sy is None:  # bajo los diagramas grandes, los subtítulos van más abajo
        big = [e for e in scene.get('elements', []) if e.get('type') in ('pitch', 'boot', 'head')]
        sy = max([1290] + [e.get('y', 830) + e.get('h', 820)/2 + 150 for e in big if e['type'] == 'pitch']
                 + [e.get('y', 800) + 380*e.get('scale', 1) + 60 for e in big if e['type'] != 'pitch'])
    fit = min(1, SAFE_SUB_W/im.width) if scene.get('safe') is not False else 1  # que no llegue a la columna de botones
    paste_scaled(fr, im, W/2, sy, (0.85 + 0.15*k)*fit)

def camera(fr, t, dur):
    z = 1.0 + 0.045*(t/max(dur, 0.1))
    if z <= 1.001: return fr
    a = np.array(fr); h, w = a.shape[:2]
    M = np.float32([[z, 0, (1-z)*w/2], [0, z, (1-z)*h/2]])
    return Image.fromarray(cv2.warpAffine(a, M, (w, h)))

def frame(scene, t, dur, base_dir):
    if 'hook' in scene:
        fr = hook(scene, t, base_dir)
        if scene.get('_subs', True): draw_words(fr, scene, t)
        return fr
    if 'autocover' in scene:
        return autocover(scene, t)  # la portada lleva su propio texto: sin subtítulos
    if 'cover' in scene:
        def mk(): return Image.open(os.path.join(base_dir, scene['cover'])).convert('RGB')
        c = cached(('cover', scene['cover']), mk)
        s = (W/c.width)*(1.0+0.05*t/dur); w, h = int(c.width*s), int(c.height*s)
        fr = Image.new('RGBA', (W, H)); fr.paste(c.resize((w, h), Image.BILINEAR), (int((W-w)/2), int((H-h)/2)))
        if t < 0.12: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255,255,255,255)), 1-t/0.12)
        return fr
    fr = bg(scene.get('bg', 'green'), t)
    for e in scene.get('elements', []): draw_element(fr, e, t, base_dir)
    fr = camera(fr, t, dur)
    if scene.get('_subs', True): draw_words(fr, scene, t)
    return fr

# ---------------- audio ----------------
# ---------------- voz (Microsoft Edge neural, gratis) ----------------
VOICE_NAME = 'es-ES-AlvaroNeural'   # voz "C" elegida: aguda, rápida, de muñeco
BASE_RATE, BASE_PITCH = 22, 70      # % de velocidad y Hz de tono sobre la voz normal

def ensure_voice():
    try: import edge_tts  # noqa
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'edge-tts'], check=True)
    return VOICE_NAME

def _edge(text, rate, pitch, out):
    """Una llamada a Edge TTS: guarda el mp3 y out+'.words.json' con el tiempo de cada palabra.
    En entornos con proxy usa su CA (variable EDGE_CA o ~/.ccr/ca-bundle.crt)."""
    code = (
        "import sys,asyncio,os,json,certifi\n"
        "ca=os.environ.get('EDGE_CA') or os.path.expanduser('~/.ccr/ca-bundle.crt')\n"
        "if os.path.exists(ca): certifi.where=lambda: ca\n"
        "import edge_tts\n"
        "async def m():\n"
        "  c=edge_tts.Communicate(sys.argv[1], sys.argv[2], rate=sys.argv[3], pitch=sys.argv[4], boundary='WordBoundary')\n"
        "  w=[]\n"
        "  with open(sys.argv[5],'wb') as f:\n"
        "    async for ch in c.stream():\n"
        "      if ch['type']=='audio': f.write(ch['data'])\n"
        "      elif ch['type']=='WordBoundary': w.append([ch['offset']/1e7,(ch['offset']+ch['duration'])/1e7,ch['text']])\n"
        "  json.dump(w,open(sys.argv[5]+'.words.json','w'))\n"
        "asyncio.run(m())\n")
    for _ in range(3):
        r = subprocess.run([sys.executable, '-c', code, text, VOICE_NAME, f'{BASE_RATE+rate:+d}%', f'{BASE_PITCH+pitch:+d}Hz', out],
                           capture_output=True)
        if r.returncode == 0 and os.path.exists(out) and os.path.getsize(out) > 500:
            return json.load(open(out + '.words.json'))
    raise RuntimeError('Edge TTS falló: ' + r.stderr.decode(errors='ignore')[-300:])

def auto_segments(text):
    """Parte el texto en trozos y da a cada uno su entonación: así no lee 'en recto'."""
    import re
    parts = [p.strip() for p in re.findall(r'[^.!?…]+(?:[.!?…]+|$)', text.replace('...', '…')) if p.strip()]
    segs = []
    for p in parts:
        if re.search(r'^¡¿|\?!$', p) and len(p) < 18:      seg = (0, 55, None)   # "¡¿Veinte?!" sorpresa
        elif p.startswith('¡') or p.endswith('!'):          seg = (10, 30, None)  # exclamación: sube y acelera
        elif p.startswith('¿') or p.endswith('?'):          seg = (6, 25, None)   # pregunta: sube
        elif p.endswith('…'):                               seg = (-10, -15, None)  # suspense: baja y frena
        elif re.match(r'^(sí|pues|eso sí|ojo|vale|bueno)\b', p, re.I): seg = (-5, -20, None)  # remate
        else:                                               seg = (0, 0, None)
        segs.append({'t': p.replace('…', '...'), 'rate': seg[0], 'pitch': seg[1]})
    return segs

def _sfx(kind):
    t = lambda d: np.arange(int(d*SR))/SR
    if kind == 'boing':
        x = t(0.45); f = 180+120*np.sin(2*np.pi*9*x)*np.exp(-x*3)+x*200
        return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*4)*0.35
    if kind == 'whistle':
        x = t(0.35); f = 600+1400*x/0.35
        return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/0.35)*0.18
    x = t(0.08); f = 900*np.exp(-x*18)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*40)*0.3

def tts(voice, out, _model=None):
    """voice: texto (entonación automática) o lista de {t, rate, pitch, fx: pop|whistle|boing}."""
    segs = auto_segments(voice) if isinstance(voice, str) else voice
    pieces, words, cur = [], [], 0
    for i, sg in enumerate(segs):
        f = f'{out}.{i}.mp3'
        wt = _edge(sg['t'], sg.get('rate', 0), sg.get('pitch', 0), f)
        a = load_wav(f)
        nz = np.where(np.abs(a) > 0.01)[0]
        s0 = max(0, nz[0]-300) if len(nz) else 0
        if len(nz): a = a[s0:nz[-1]+600]
        pre = 0
        fx = sg.get('fx')
        if fx == 'pop':
            p_ = np.concatenate([_sfx('pop'), np.zeros(1500)]); pre = len(p_); a = np.concatenate([p_, a])
        elif fx in ('whistle', 'boing'): a = np.concatenate([a, np.zeros(800), _sfx(fx)])
        base = (cur + pre - s0) / SR
        words += [[base + w0, base + w1, txt] for w0, w1, txt in wt]
        gap = np.zeros(int(0.09*SR))
        pieces += [a, gap]; cur += len(a) + len(gap)
    x = np.concatenate(pieces) if pieces else np.zeros(1)
    raw = out + '.raw.wav'
    with wave.open(raw, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32767).astype(np.int16).tobytes())
    # sonido "de tele": brillo + compresión + volumen constante
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af',
                    'highpass=f=90,equalizer=f=3500:t=q:w=1:g=4,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,loudnorm=I=-15',
                    '-ar', str(SR), '-ac', '1', out], check=True)
    return words

def load_wav(f):
    d = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', str(SR), '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout
    return np.frombuffer(d, np.int16).astype(np.float32)/32768

def pop_snd(f0):
    t = np.arange(int(0.09*SR))/SR; f = f0*np.exp(-t*18)+300
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*40)*0.5
def whoosh():
    n = int(0.35*SR); x = np.convolve(np.random.default_rng(1).standard_normal(n), np.ones(30)/30, 'same')
    return x*np.sin(np.linspace(0, np.pi, n))**2*0.6

def pop_times(scene):
    ts = [0.0]
    for e in scene.get('elements', []):
        if e['type'] == 'icons':
            ts += [e.get('t', 0) + i*e.get('stagger', 0.045) for i in range(0, e.get('count', 40), 5)]
        elif e['type'] != 'mascot' or e.get('enter') != 'run':
            ts.append(e.get('t', 0))
    return sorted(set(ts))

LUFS = -14  # volumen al que TikTok e Instagram igualan los vídeos
def loudness(f):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True, errors='ignore').stderr
    return float(r.rsplit('I:', 1)[1].split('LUFS')[0])

# ---------------- main ----------------
def main():
    spec_path, out = sys.argv[1], sys.argv[2]; stills = '--stills' in sys.argv
    spec = json.load(open(spec_path)); base_dir = os.path.dirname(os.path.abspath(spec_path))
    work = os.path.join(base_dir, 'build'); os.makedirs(work, exist_ok=True)
    scenes = [safe_layout(sc, base_dir) for sc in spec['scenes']]
    for sc in scenes: sc['_subs'] = spec.get('subtitles', True) and sc.get('subtitles', True)
    if stills:
        sd = os.path.join(base_dir, 'stills'); os.makedirs(sd, exist_ok=True)
        for i, sc in enumerate(scenes):
            d = sc.get('min_dur', 5)
            frame(sc, d-0.3, d, base_dir).convert('RGB').resize((540, 960)).save(os.path.join(sd, f's{i+1}.jpg'), quality=88)
        print('stills en', sd); return
    model = ensure_voice()
    durs, voices = [], []
    for i, sc in enumerate(scenes):
        vf = os.path.join(work, f'v{i+1}.wav')
        if sc.get('voice'):
            off = 0.05 if 'hook' in sc else 0.25; sc['_off'] = off
            sc['_words'] = [[w0+off, w1+off, t] for w0, w1, t in tts(sc['voice'], vf, model)]; v = load_wav(vf)
        else: v = np.zeros(1)
        voices.append(v)
        durs.append(round(max(sc.get('min_dur', 3.5), len(v)/SR + sc.get('_off', 0.25) + 0.45), 2))
    # vídeo por escena
    files = []
    for i, (sc, d) in enumerate(zip(scenes, durs)):
        f = os.path.join(work, f's{i+1}.mp4'); tmp = f + '.tmp.mp4'
        p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                              '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
        for k in range(int(round(d*FPS))): p.stdin.write(frame(sc, k/FPS, d, base_dir).convert('RGB').tobytes())
        p.stdin.close()
        if p.wait() != 0: sys.exit('fallo al codificar escena %d' % (i+1))
        os.replace(tmp, f); files.append(f); print(f'escena {i+1}/{len(scenes)} ({d}s)', flush=True)
    lst = os.path.join(work, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
    silent = os.path.join(work, 'video.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', silent], check=True)
    # audio
    T = sum(durs); N = int(T*SR); voice = np.zeros(N); sfx = np.zeros(N); start = 0
    for i, (sc, d, v) in enumerate(zip(scenes, durs, voices)):
        a = int((start+sc.get('_off', 0.25))*SR); voice[a:a+len(v)] += v[:N-a]
        for j, pt in enumerate(pop_times(sc)):
            s = whoosh() if pt == 0 else pop_snd(700 + (j*137) % 500)
            b = int((start+pt)*SR); sfx[b:b+len(s)] += s[:N-b]
        start += d
    mstyle = spec.get('music', 'a')
    mus = np.zeros(N)
    if mstyle in ('a', 'b'):
        m = master((style_a if mstyle == 'a' else style_b)(T), T); mus[:len(m)] = m[:N]
    # música audible pero por debajo de la voz: baja cuando habla Tikitaka y sube en los huecos
    env = np.convolve(np.abs(voice), np.ones(int(0.25*SR))/(0.25*SR), 'same')
    duck = 1 - 0.55*np.clip(env/0.04, 0, 1)
    mix = voice + sfx*0.3 + mus*spec.get('music_vol', 0.2)*duck
    mix = mix/np.max(np.abs(mix))*0.89
    wav = os.path.join(work, 'mix.wav')
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes())
    gain = LUFS - loudness(wav)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-af', f'volume={gain:.2f}dB,aresample=176400,alimiter=limit=0.84:level=false:attack=3:release=60,aresample={SR}',
                    '-c:a', 'aac', '-b:a', '160k', '-shortest', out], check=True)
    print('OK', out, f'{T:.1f}s')

if __name__ == '__main__':
    main()
