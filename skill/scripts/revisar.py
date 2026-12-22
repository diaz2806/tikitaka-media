#!/usr/bin/env python3
"""Revisión de un vídeo antes de publicarlo.   python3 revisar.py video.mp4 [hoja.png]

Comprueba formato, duración, volumen y picos, y guarda una hoja de 12 fotogramas con las zonas que tapan TikTok e
Instagram en rojo: MÍRALA, y ningún título, subtítulo ni cara puede caer debajo. Sale con código 1 si algo falla.
"""
import json, re, subprocess, sys

def main(video, sheet):
    p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', video], capture_output=True, text=True, check=True).stdout)
    v = next(s for s in p['streams'] if s['codec_type'] == 'video'); a = [s for s in p['streams'] if s['codec_type'] == 'audio']
    dur = float(p['format']['duration'])
    checks = [('tamaño 1080x1920', (v['width'], v['height']) == (1080, 1920), f"{v['width']}x{v['height']}"),
              ('códec compatible', v['codec_name'] == 'h264' and v['pix_fmt'] == 'yuv420p', f"{v['codec_name']} {v['pix_fmt']}"),
              ('duración 12-35 s', 12 <= dur <= 35, f'{dur:.1f} s'), ('tiene audio', bool(a), str(len(a)))]
    if a:
        log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', video, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, errors='ignore').stderr
        tail = log[log.rindex('Summary:'):]
        i, tp = float(re.search(r'I:\s*(-?[\d.]+|-inf)', tail)[1]), float(re.search(r'Peak:\s*(-?[\d.]+|-inf)', tail)[1])
        checks += [('volumen -14 LUFS (±1)', abs(i + 14) <= 1, f'{i} LUFS'), ('picos por debajo de -0,9', tp <= -0.9, f'{tp} dBTP')]
    red = 'color=red@0.35:t=fill'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', video, '-vf', f'fps=12/{dur},scale=250:-2,drawbox=0:0:iw:ih*0.13:{red},drawbox=0:ih*0.78:iw:ih*0.22:{red},'
                    'drawbox=iw*0.83:ih*0.4:iw*0.17:ih*0.38:color=red@0.2:t=fill,tile=6x2:padding=4', '-frames:v', '1', '-update', '1', sheet], check=True)
    for name, ok, got in checks: print(f"{'OK   ' if ok else 'FALLA'} {name}: {got}")
    print('Hoja para mirar:', sheet)
    return all(ok for _, ok, _ in checks)

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(0 if main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else sys.argv[1].rsplit('.', 1)[0] + '_revision.png') else 1)
