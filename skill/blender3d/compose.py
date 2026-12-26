#!/usr/bin/env python3
"""Monta el vídeo final de un truco de Blender: fotogramas + brillo + subtítulos + audio.
  python3 compose.py TRUCO DIR OUT.mp4
DIR tiene voz.json, v0..v6.wav y v/ (f_XXXX.png y shots.json de truco.py)."""
import cv2, json, os, re, shutil, subprocess, sys, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
TR, D, OUT = sys.argv[1:4]
HERE = os.path.dirname(os.path.abspath(__file__)); F3 = os.path.join(HERE, '..', 'futbolin3d')
W, H, FPS = 1080, 1920, 30
voz = json.load(open(os.path.join(D, 'voz.json'))); SH = json.load(open(os.path.join(D, 'v', 'shots.json')))
# audio: el mismo mezclador que el motor web (voz + golpes + red + música)
A = os.path.join(HERE, '..', '_aud_' + TR); os.makedirs(A, exist_ok=True)  # carpeta propia: no pisa futbolin3d
for i in range(len(voz)): shutil.copy(os.path.join(D, f'v{i}.wav'), os.path.join(A, f'v{i}.wav'))
shutil.copy(os.path.join(D, 'v', 'shots.json'), os.path.join(A, 'shots.json')); shutil.copy(os.path.join(F3, 'audio_trucos.py'), A)
lufs = float(subprocess.run([sys.executable, 'audio_trucos.py', TR], cwd=A, capture_output=True, text=True, check=True).stdout.split()[0])
shutil.copy(os.path.join(A, 'mix.wav'), os.path.join(D, 'mix.wav')); shutil.rmtree(A)
# subtítulos (port de subs() de trucos.js)
FONT = ImageFont.truetype(os.path.join(F3, 'node_modules/@fontsource/archivo/files/archivo-latin-800-normal.woff'), 74)
END = re.compile(r'[.,?!…]$')
def groups(i):
    w = [(x[0] + .1, x[1] + .1, x[2]) for x in voz[i]['w']]; raw = voz[i]['txt'].split(' '); gr = []; cur = []
    for j, x in enumerate(w):
        t = raw[j] if j < len(raw) else x[2]; cur.append((x[0], x[1], t)); nxt = raw[j + 1] if j + 1 < len(raw) else ''
        if END.search(t) or (len(cur) == 4 and not END.search(nxt)) or len(cur) == 5: gr.append(cur); cur = []
    if cur: gr.append(cur)
    return w, gr
GR = [groups(i) for i in range(len(voz))]; cache = {}
def subs(i, L):
    w, gr = GR[i]
    if not gr or L > w[-1][1] + .5: return None
    gi = 0
    for k, y in enumerate(gr):
        if L >= y[0][0] - .03: gi = k
    G = gr[gi]; state = tuple((L >= x[0] - .02, j == len(G) - 1 or L < G[j + 1][0]) for j, x in enumerate(G)); key = (i, gi, state)
    if key in cache: return cache[key]
    sp = 20; tw = [FONT.getlength(x[2]) for x in G]; rows = [[]]; acc = 0
    for j in range(len(G)):
        if acc + tw[j] > 760 and rows[-1]: rows.append([]); acc = 0
        rows[-1].append(j); acc += tw[j] + sp
    sh = Image.new('L', (W, H), 0); fg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); df = ImageDraw.Draw(fg)
    for ri, row in enumerate(rows):
        x = 540 - (sum(tw[j] for j in row) + sp * (len(row) - 1)) / 2; y = 1360 + (ri - (len(rows) - 1) / 2) * 88
        for j in row:
            on, cur = state[j]; fill = ((255, 210, 60, 255) if cur else (255, 255, 255, 255)) if on else (255, 255, 255, 140)
            ds.text((x, y + 4), G[j][2], font=FONT, anchor='lm', fill=166, stroke_width=4, stroke_fill=166)
            df.text((x, y), G[j][2], font=FONT, anchor='lm', fill=fill, stroke_width=4, stroke_fill=(20, 12, 8, 191)); x += tw[j] + sp
    sh = sh.filter(ImageFilter.GaussianBlur(9)); layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); layer.putalpha(sh); layer.alpha_composite(fg)
    a = np.asarray(layer).astype(np.float32); cache[key] = (a[..., :3], a[..., 3:] / 255); return cache[key]
yy, xx = np.mgrid[0:H, 0:W]; vig = (1 - .28 * (((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .45) / (H * .7)) ** 2)).clip(.6, 1).astype(np.float32)[..., None]
frames = sorted(glob.glob(os.path.join(D, 'v', 'f_*.png')))
enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', os.path.join(D, 'mix.wav'),
    '-af', f'volume={-13.4 - lufs:.2f}dB,aresample=176400,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=44100',
    '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', OUT], stdin=subprocess.PIPE)
for n, fp in enumerate(frames):
    im = cv2.cvtColor(cv2.imread(fp), cv2.COLOR_BGR2RGB); im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4)
    sm_ = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32); br = np.clip(sm_ - 200, 0, None) * 2.2
    br = cv2.GaussianBlur(br, (0, 0), 9) + cv2.GaussianBlur(br, (0, 0), 3) * .5; glow = cv2.resize(br, (W, H), interpolation=cv2.INTER_LINEAR)
    f = (im.astype(np.float32) + glow * .45) * vig
    t = n / FPS; i = len(SH) - 1
    while i and t < SH[i][0]: i -= 1
    s = subs(i, t - SH[i][0])
    if s is not None: f = f * (1 - s[1]) + s[0] * s[1]
    enc.stdin.write(np.clip(f, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('OK', OUT, len(frames))
