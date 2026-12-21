import json, os, shutil
OUT = '/home/claude/tanda2/specs'
os.makedirs(OUT, exist_ok=True)

def cover(q, badge=None, pose='point', v=None):
    d = {"autocover": q, "pose": pose, "min_dur": 2.8, "voice": [{"t": v or q, "rate": 6, "pitch": 25, "fx": "pop"}]}
    if badge: d["badge"] = badge
    return d
def T(text, size=120, color='yellow', y=230, t=0, **k): return dict(type='title', text=text, size=size, color=color, y=y, t=t, **k)
def B(text, y=650, t=0.3, size=170, **k): return dict(type='badge', text=text, y=y, t=t, size=size, **k)
def P(text, y=1080, t=1.0, bg='red', size=54, **k): return dict(type='pill', text=text, y=y, t=t, bg=bg, size=size, **k)
def I(path, x=540, y=700, h=500, t=0.3, **k): return dict(type='image', path=path, x=x, y=y, h=h, t=t, **k)
def M(pose, x=860, h=430, t=0.4, **k): return dict(type='mascot', pose=pose, x=x, y=k.pop('y', 1880), h=h, t=t, **k)
def S(bg, voice, els, dur=4.5, **k): return dict(bg=bg, voice=voice, elements=els, min_dur=dur, **k)
def V(*segs):  # (texto, rate, pitch, fx)
    out = []
    for s in segs:
        if isinstance(s, str): s = (s, 0, 0, None)
        t, r, p, fx = (list(s) + [0, 0, None])[:4]
        d = {"t": t, "rate": r, "pitch": p}
        if fx: d["fx"] = fx
        out.append(d)
    return out
CTA = S('green', V(("¿Lo sabías?", 6, 30), ("¡Soy Tikitaka! Síguenos para más curiosidades.", 8, 25, 'pop')),
        [T('¿LO SABÍAS?', 160, 'yellow', 300), P('SÍGUENOS PARA MÁS', 560, 0.4, size=56),
         M('run', 540, 600, 0, y=1800, enter='run')], 3.8)
CTA_T = S('green', V(("Guárdalo y pruébalo en tu próximo partido.", 4, 15), ("¡Soy Tikitaka! Síguenos para más trucos.", 8, 25, 'pop')),
          [T('¡GUÁRDALO!', 150, 'yellow', 300), P('Y PRUÉBALO EN TU PRÓXIMO PARTIDO', 560, 0.5, size=46),
           M('run', 540, 600, 0, y=1800, enter='run')], 4.0)


def H(text, voice, pose='point', bg='blue', image=None, ih=380, iy=860):
    d = {"hook": text, "pose": pose, "bg": bg, "min_dur": 2.4, "voice": voice, "sub_y": 1150}
    if image: d.update(image=image, image_h=ih, image_y=iy)
    return d
CTA_N = S('green', V(("¿Lo sabías?", 6, 30), ("¡Soy Tikitaka! Feliz Navidad, y síguenos para más curiosidades.", 8, 25, 'pop')),
        [T('¡FELIZ NAVIDAD!', 120, 'yellow', 300), P('SÍGUENOS PARA MÁS', 560, 0.4, size=56),
         M('run', 540, 600, 0, y=1800, enter='run')], 4.2)
SRC = '/home/claude/tanda'
V_ = {}
# 22 · Te enseña: parar penaltis (segunda parte del vídeo que funcionó)
V_['2026-12-22-1400-te-ensena-parar-penaltis'] = dict(files=['porteria_frente.png'], scenes=[
    H('¡Así se para un penalti!', V(("¡Ayer te enseñé a tirarlos...", 10, 30), ("hoy, a pararlos!", 12, 45, 'boing')), 'point', 'red', 'porteria_frente.png'),
    S('blue', V(("Lo primero: no te tires antes de tiempo.", -2, 0), ("¡Si te mueves pronto, te la cambian de lado!", 10, 35)),
      [T('ESPERA', 160, 'yellow', 240), I('porteria_frente.png', 540, 720, 380, 0.4), P('NO TE TIRES ANTES', 1080, 1.4)], 5.0),
    S('purple', V(("Mira el pie de apoyo del que tira.", 2, 10), "Muchas veces apunta hacia donde va a ir el balón."),
      [T('PIE DE APOYO', 130, 'white', 220), P('TE CHIVA EL LADO', 560, 0.9, bg='yellow'), M('think', 540, 560, 0.4)], 5.0),
    S('orange', V(("Hazte grande: brazos abiertos y muévete sobre la línea.", 2, 10), ("¡Que el tirador vea la portería pequeñita!", 10, 35, 'pop')),
      [T('HAZTE GRANDE', 130, 'yellow', 220), P('UN PIE EN LA LÍNEA', 560, 1.0, size=50), M('wave', 540, 560, 0.4)], 5.2),
    S('green', V(("Y cuando te tires, ve hacia delante, no hacia atrás.", 2, 10), ("¡Llegas antes al balón!", 10, 35, 'whistle')),
      [T('HACIA DELANTE', 120, 'white', 220), dict(type='path', points=[[540, 1150], [420, 980], [250, 860]], t=0.6, dur=1.0, color='yellow', width=14), M('point', 860, 400, 0.5)], 4.8),
    CTA_T])
# 23 · Te enseña: la croqueta
V_['2026-12-23-1400-te-ensena-croqueta'] = dict(files=[], scenes=[
    H('¡El regate más fácil del mundo!', V(("¡Este regate lo puedes hacer...", 10, 30), ("desde hoy mismo!", 12, 45, 'boing')), 'shock', 'orange'),
    S('blue', V(("Se llama la croqueta.", 0, 10), ("¡Y no, no se come!", 10, 40, 'pop'), "Es pasarte el balón de un pie al otro, muy rápido."),
      [T('LA CROQUETA', 140, 'yellow', 240), P('DE UN PIE AL OTRO', 600, 1.6), M('think', 540, 580, 0.3)], 5.2),
    S('purple', V(("Cuando el rival se lance a por el balón...", -2, 0), ("¡toque con el interior de un pie...", 8, 25), ("y enseguida con el otro!", 10, 35, 'whistle')),
      [T('TOC... TOC', 150, 'white', 240), dict(type='path', points=[[300, 900], [540, 860], [800, 900]], t=0.8, dur=0.8, color='yellow', width=14), P('¡RAPIDÍSIMO!', 1150, 2.0, bg='yellow')], 5.2),
    S('orange', V(("El balón se mueve de lado y el rival se queda clavado.", 2, 10), ("¡Ya lo has pasado!", 10, 40, 'boing')),
      [T('¡CLAVADO!', 160, 'yellow', 260), M('shock', 540, 580, 0.3)], 4.6),
    S('green', V(("Truco: practícalo despacio, y ve subiendo la velocidad.", 2, 10), ("¡Cuanto más rápido, mejor!", 8, 30)),
      [T('DESPACIO...', 130, 'white', 220), P('Y LUEGO RÁPIDO', 560, 1.4), M('run', 540, 560, 0.3)], 4.6),
    CTA_T])
# 24 · Navidad: la tregua de 1914
V_['2026-12-24-1400-navidad-tregua-1914'] = dict(files=['arbol.png', 'copo.png'], scenes=[
    H('¡Una guerra se paró por el fútbol!', V(("¡Una guerra se paró en Navidad...", 10, 30), ("y salió un balón!", 12, 45, 'boing')), 'shock', 'red', 'arbol.png', 420, 840),
    S('blue', V(("Navidad de mil novecientos catorce, Primera Guerra Mundial.", -6, -10), "Soldados británicos y alemanes, en trincheras separadas a veces por unos treinta metros."),
      [B('1914', 560), I('copo.png', 200, 300, 160, 0.2, wobble=6), I('copo.png', 880, 1080, 130, 0.8, wobble=6)], 5.8),
    S('purple', V(("En Nochebuena, los alemanes pusieron árboles de Navidad y cantaron villancicos.", 0, 5), ("¡Y los británicos les cantaron de vuelta!", 8, 30, 'pop')),
      [T('VILLANCICOS', 130, 'yellow', 230), I('arbol.png', 540, 820, 560, 0.4)], 5.8),
    S('orange', V(("Al día siguiente salieron de las trincheras:", -2, 0), "se dieron la mano, cambiaron comida y regalos...", ("¡y en algunos sitios, jugaron al fútbol!", 10, 40, 'whistle')),
      [T('¡FÚTBOL!', 160, 'white', 260), P('ENTRE ENEMIGOS', 600, 1.2, bg='yellow'), M('run', 540, 600, 0.6)], 6.2),
    S('green', V(("No fue un partido oficial, sino pachangas improvisadas.", 0, 5), ("Pero un teniente alemán escribió en una carta que ganaron ellos: ¡tres a dos!", 8, 30, 'boing')),
      [T('PACHANGAS', 140, 'yellow', 230), B('3-2', 700, 1.8, 200), M('point', 860, 400, 0.4)], 6.2),
    CTA_N])
# 25 · Te enseña: cabecear
V_['2026-12-25-1400-te-ensena-cabecear'] = dict(files=[], scenes=[
    H('¡Si cabeceas así, te va a doler!', V(("¡Si cabeceas con la coronilla...", 10, 30), ("te va a doler!", 12, 45, 'boing')), 'shock', 'purple'),
    S('blue', V(("Se golpea con la frente.", 0, 10), ("¡Es la parte más dura y plana de la cabeza!", 8, 30), "Y así diriges el balón."),
      [T('CON LA FRENTE', 130, 'yellow', 240), P('NI CORONILLA NI NARIZ', 600, 1.2, size=48), M('point', 540, 560, 0.3)], 5.0),
    S('purple', V(("Ojos abiertos hasta el último momento.", 2, 10), ("¡Si los cierras, no sabes adónde va!", 8, 30, 'pop')),
      [T('OJOS ABIERTOS', 130, 'white', 240), M('think', 540, 580, 0.3)], 4.6),
    S('orange', V(("Cuello firme y ve tú a por el balón:", 2, 10), ("¡no esperes a que te dé a ti!", 10, 35, 'whistle')),
      [T('VE A POR ÉL', 140, 'yellow', 240), P('CUELLO FIRME', 600, 1.0, bg='yellow'), M('wave', 540, 560, 0.3)], 4.8),
    S('green', V(("Para meterla, apunta hacia abajo:", 2, 10), ("¡al portero le cuesta mucho más un balón que bota!", 8, 30, 'boing')),
      [T('HACIA ABAJO', 140, 'white', 220), dict(type='path', points=[[540, 520], [620, 800], [820, 1080]], t=0.6, dur=1.0, color='yellow', width=14), M('point', 200, 400, 0.4, flip=True)], 5.0),
    CTA_T])
# 26 · Navidad: Boxing Day 1963
V_['2026-12-26-1400-navidad-boxing-day-66-goles'] = dict(files=['copo.png'], scenes=[
    H('¡66 goles en un solo día!', V(("¡Sesenta y seis goles...", 10, 30), ("en un solo día!", 12, 45, 'boing')), 'shock', 'red'),
    S('blue', V(("En Inglaterra, el día después de Navidad se juega al fútbol: el Boxing Day.", 0, 5), "Y el de mil novecientos sesenta y tres fue una locura."),
      [T('BOXING DAY', 140, 'yellow', 240), B('1963', 650, 0.8), I('copo.png', 880, 300, 140, 0.2, wobble=6)], 5.5),
    S('purple', V(("En primera división se jugaron diez partidos...", -2, 0), ("¡y cayeron sesenta y seis goles!", 10, 40, 'whistle'), "Más de seis por partido."),
      [T('10 PARTIDOS', 120, 'white', 230), B('66', 680, 1.4, 240), P('¡GOLES!', 1050, 2.2, bg='yellow')], 5.5),
    S('orange', V(("El más loco: Fulham, diez; Ipswich, uno.", 2, 10), ("¡Y el Ipswich había sido campeón de liga solo año y medio antes!", 8, 35, 'boing')),
      [B('10-1', 620, 0.4, 210), P('¡EL EXCAMPEÓN!', 1000, 1.8), M('shock', 860, 400, 0.4)], 5.8),
    S('green', V(("Y un jugador del Fulham, Graham Leggat, marcó tres goles...", 2, 10), ("¡en tres minutos!", 12, 45, 'pop')),
      [T('HAT-TRICK', 140, 'yellow', 230), B('3 MIN', 650, 0.9, 190), M('point', 200, 400, 0.4, flip=True)], 5.0),
    CTA_N])

import os, shutil, json
for name, v in V_.items():
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    for fn in v['files']:
        p = fn if os.path.exists(fn) else os.path.join(SRC, fn)
        shutil.copy(p, d)
    json.dump({"music": "a", "music_vol": 0.2, "scenes": v['scenes']}, open(os.path.join(d, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V_))
