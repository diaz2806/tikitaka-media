#!/usr/bin/env python3
"""Futbolín 3D.  Dentro de esta carpeta: npm install; python3 voz.py (o voz_TRUCO.py); luego
  python3 render.py prueba        -> hoja.png con 4 fotogramas por escena
  python3 render.py video.mp4 [truco] -> vídeo final (unos 7 min en un PC sin gráfica)
Necesita ffmpeg, playwright con chromium, y las librerías del motor normal."""
import base64, functools, http.server, io, json, os, shutil, subprocess, sys, threading
from PIL import Image
from playwright.sync_api import sync_playwright
out = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
test = out == 'prueba'
truco = sys.argv[2] if len(sys.argv) > 2 else ''  # p. ej. olimpico: usa olimpico.js y audio_olimpico.py
pagina = f'e={truco or "escena"}'; audio = [f'audio{"_" + truco if truco else ""}.py']
if truco.startswith('h_'): pagina, audio = f'e=historia&s={truco[2:]}', ['audio_historia.py', truco[2:]]  # historias.json
elif truco and not os.path.exists(truco + '.js'): pagina, audio = f'e=trucos&t={truco}', ['audio_trucos.py', truco]  # los de trucos.json
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=os.path.dirname(os.path.abspath(__file__))))
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
    g = b.new_page(); g.on('pageerror', lambda e: print('ERROR', e))
    g.goto(f'http://127.0.0.1:{srv.server_port}/index.html?k={".33" if test else "1"}&{pagina}'); g.wait_for_function('window.ready', timeout=120000)
    shots, dur = g.evaluate('SHOTS'), g.evaluate('DUR'); json.dump(shots, open('shots.json', 'w'))
    frame = lambda t: base64.b64decode(g.evaluate('t=>shot(t)', t).split(',')[1])
    if test:
        ims = [Image.open(io.BytesIO(frame(a + d*k))) for a, d in shots for k in (.05, .4, .7, .96)]; w, h = ims[0].size
        sheet = Image.new('RGB', (w*7, h*((len(ims)+6)//7)))
        for i, im in enumerate(ims): sheet.paste(im, (i % 7*w, i//7*h))
        sheet.save('hoja.png'); print('hoja.png'); sys.exit()
    shutil.rmtree('frames', ignore_errors=True); os.makedirs('frames')
    for i in range(int(dur*30)): open(f'frames/{i:04d}.jpg', 'wb').write(frame(i/30))
    b.close()
lufs = float(subprocess.run([sys.executable, *audio], capture_output=True, text=True, check=True).stdout.split()[0])
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', 'frames/%04d.jpg', '-i', 'mix.wav', '-af',
    f'volume={-13.4-lufs:.2f}dB,aresample=176400,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=44100', '-c:v', 'libx264', '-crf', '19',
    '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', out], check=True); print('OK', out)
