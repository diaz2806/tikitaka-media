import json, os, shutil
OUT = '/home/claude/t6/specs'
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

SRC = os.path.dirname(os.path.abspath(__file__))
def FIN(q):
    return S('green', V((q, 6, 28), ("¡Soy Tikitaka! Síguenos para más.", 8, 25, 'pop')),
             [T('¡SÍGUENOS!', 150, 'yellow', 300), P('PARA MÁS HISTORIAS', 560, 0.4, size=52), M('run', 540, 600, 0, y=1800, enter='run')], 2.8)
D = 2.6

V_ = {}
V_['2027-01-06-1800-leicester-5000-a-1'] = dict(files=['trofeo.png'], scenes=[
    H('¡Campeón pagándose 5.000 a 1!', V(("¡Las apuestas pagaban cinco mil a uno...", 10, 30), ("si este equipo ganaba la liga!", 12, 45, 'boing')), 'shock', 'red', 'trofeo.png'),
    S('blue', V(("Leicester City, verano de dos mil quince.", 0, 5)), [T('LEICESTER 2015', 110), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Un año antes iba último...", 2, 10), ("¡y se salvó de milagro!", 8, 30, 'pop')), [T('ÚLTIMO', 150, 'white'), P('¡SE SALVÓ!', 640, 1.2, size=56), M('think', 860, 400, 0.4)], 2.8),
    S('orange', V(("Nadie daba un duro por ellos.", 2, 10), ("Un euro apostado pagaba cinco mil.", 6, 25)), [B('5000-1', 640, 0.3, 150), M('shock', 860, 400, 0.6)], 3.0),
    S('red', V(("Y en mayo de dos mil dieciséis...", 2, 10), ("¡campeones de la Premier!", 10, 40, 'whistle')), [T('¡CAMPEONES!', 140), I('trofeo.png', 540, 820, 380, 0.5, wobble=5)], 3.0),
    FIN("¿Habrías apostado por ellos?")])
V_['2027-01-06-1930-gol-11-segundos'] = dict(files=['cronometro.png'], scenes=[
    H('¡Gol a los 11 segundos!', V(("¡Un gol en un Mundial...", 10, 30), ("a los once segundos!", 12, 45, 'boing')), 'shock', 'orange', 'cronometro.png'),
    S('blue', V(("Mundial de dos mil dos. Turquía contra Corea del Sur.", 0, 5)), [T('MUNDIAL 2002', 110), M('point', 860, 420, 0.4)], D),
    S('purple', V(("El partido acaba de empezar...", 2, 10), ("¡y Turquía ya tiene el balón en el área!", 8, 30, 'pop')), [I('cronometro.png', 540, 700, 360, 0.3), P('¡YA!', 1050, 1.0, size=60)], 2.8),
    S('orange', V(("Hakan Shukur chuta...", 4, 20), ("¡y gol!", 12, 45, 'whistle')), [T('HAKAN ŞÜKÜR', 110), dict(type='path', points=[[220, 1000], [540, 760], [880, 560]], t=0.4, dur=0.7, color='yellow', width=14), M('shock', 860, 400, 0.6)], 2.6),
    S('red', V(("Once segundos: el gol más rápido de la historia de los Mundiales.", 4, 15), ("¡Y sigue siendo récord!", 10, 35, 'pop')), [B("11''", 640, 0.3, 210), P('RÉCORD', 1000, 1.4, size=60)], 3.4),
    FIN("¿Cuánto tardas tú en marcar?")])
V_['2027-01-07-1800-remontada-estambul'] = dict(files=['trofeo.png'], scenes=[
    H('¡Perdían 3-0 al descanso… y ganaron!', V(("¡Perdían tres a cero en el descanso...", 10, 30), ("y ganaron la Champions!", 12, 45, 'boing')), 'shock', 'purple', 'trofeo.png'),
    S('blue', V(("Final de la Champions de dos mil cinco, en Estambul.", 0, 5)), [T('ESTAMBUL 2005', 110), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Al descanso, el Milan gana tres a cero al Liverpool...", 2, 10), ("¡la final parece acabada!", 8, 30, 'pop')), [B('3-0', 640, 0.3, 210), M('think', 860, 400, 0.6)], 3.0),
    S('orange', V(("Pero el Liverpool marca tres goles...", 2, 10), ("¡en solo seis minutos!", 10, 40, 'whistle')), [B('3-3', 560, 0.3, 190), P('¡EN 6 MINUTOS!', 1000, 1.2, size=56)], 2.8),
    S('red', V(("Penaltis: Dudek para el último...", 4, 15), ("¡y el Liverpool es campeón de Europa!", 8, 30, 'pop')), [T('¡CAMPEONES!', 140), I('trofeo.png', 540, 820, 380, 0.5, wobble=5)], 3.0),
    FIN("¿Has visto una remontada así?")])
V_['2027-01-07-1930-ronaldinho-ovacion'] = dict(files=[], scenes=[
    H('¡El Bernabéu aplaudió a un jugador del Barça!', V(("¡El Bernabéu se puso en pie...", 10, 30), ("para aplaudir a un jugador del Barça!", 12, 45, 'boing')), 'shock', 'blue'),
    S('blue', V(("Noviembre de dos mil cinco. Real Madrid contra Barça.", 0, 5)), [T('EL CLÁSICO', 140), P('2005', 620, 0.6, size=56), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Ronaldinho arranca por la izquierda...", 2, 10), ("¡y se va de dos defensas!", 8, 30, 'pop')), [T('RONALDINHO', 130, 'white'), M('run', 540, 560, 0.3, enter='run')], 2.8),
    S('orange', V(("Marca dos goles...", 2, 10), ("y el Barça gana cero a tres.", 6, 25, 'whistle')), [B('0-3', 640, 0.3, 210)], 2.6),
    S('red', V(("Y la afición del Madrid...", 4, 15), ("¡le despide con una ovación!", 10, 35, 'boing')), [T('¡OVACIÓN!', 150), M('shock', 860, 400, 0.6)], 2.8),
    FIN("¿Lo recuerdas?")])
V_['2027-01-08-1800-alaves-final-5-4'] = dict(files=['trofeo.png'], scenes=[
    H('¡Una final que acabó 5-4!', V(("¡Una final europea...", 10, 30), ("que acabó cinco a cuatro!", 12, 45, 'boing')), 'shock', 'orange', 'trofeo.png'),
    S('blue', V(("Copa de la UEFA, dos mil uno. Liverpool contra Alavés.", 0, 5)), [T('UEFA 2001', 120), M('point', 860, 420, 0.4)], D),
    S('purple', V(("El Liverpool gana tres a uno...", 2, 10), ("¡pero el Alavés empata cuatro a cuatro casi al final!", 8, 30, 'pop')), [B('4-4', 640, 0.3, 210), M('shock', 860, 400, 0.6)], 3.2),
    S('orange', V(("Prórroga con gol de oro.", 2, 10), ("¡Y el Alavés se queda con nueve!", 8, 30)), [T('GOL DE ORO', 130, 'white'), B('9', 760, 1.2, 170)], 3.0),
    S('red', V(("Falta, centro...", 4, 15), ("¡y gol en propia puerta!", 10, 40, 'boing')), [T('¡EN PROPIA!', 140), I('trofeo.png', 540, 820, 360, 0.6, wobble=5)], 2.6),
    FIN("¿Conocías esta final?")])
V_['2027-01-08-1930-grecia-euro-2004'] = dict(files=['trofeo.png'], scenes=[
    H('¡Nadie daba un duro por ellos… y ganaron!', V(("¡Nadie daba un duro por Grecia...", 10, 30), ("y ganó la Eurocopa!", 12, 45, 'boing')), 'shock', 'blue', 'trofeo.png'),
    S('blue', V(("Eurocopa dos mil cuatro, en Portugal.", 0, 5)), [T('EURO 2004', 130), M('point', 860, 420, 0.4)], D),
    S('purple', V(("En el primer partido...", 2, 10), ("¡Grecia gana a la anfitriona, Portugal!", 8, 30, 'pop')), [P('¡SORPRESA!', 620, 0.8, size=60), M('shock', 540, 560, 0.3)], 2.8),
    S('orange', V(("Y llegan a la final...", 2, 10), ("¡otra vez contra Portugal!", 8, 30)), [T('LA FINAL', 140, 'white'), M('think', 860, 400, 0.5)], 2.6),
    S('red', V(("Cabezazo de Charisteas, uno a cero...", 4, 15), ("¡Grecia, campeona de Europa!", 10, 35, 'whistle')), [B('1-0', 560, 0.3, 180), I('trofeo.png', 540, 960, 320, 0.8, wobble=5)], 3.0),
    FIN("¿La mayor sorpresa de la historia?")])
V_['2027-01-09-1800-maracanazo'] = dict(files=[], scenes=[
    H('¡Un estadio entero en silencio!', V(("¡Casi doscientas mil personas...", 10, 30), ("en completo silencio!", 12, 45, 'boing')), 'shock', 'purple'),
    S('blue', V(("Mundial de mil novecientos cincuenta, en el Maracaná.", 0, 5)), [T('BRASIL 1950', 120), M('point', 860, 420, 0.4)], D),
    S('purple', V(("A Brasil le valía el empate para ser campeón.", 2, 10)), [P('LE VALE EL EMPATE', 620, 0.4, size=52), M('think', 860, 400, 0.5)], 2.8),
    S('orange', V(("Brasil marca primero...", 2, 10), ("pero Uruguay empata.", 6, 25, 'pop')), [B('1-1', 640, 0.3, 210)], 2.6),
    S('red', V(("Minuto setenta y nueve: Ghiggia...", 4, 15), ("¡gol de Uruguay, campeona del mundo!", 10, 40, 'whistle')), [B("79'", 560, 0.3, 180), T('¡MARACANAZO!', 110, 'yellow', 1000, 1.2)], 3.2),
    FIN("¿Conocías el Maracanazo?")])
V_['2027-01-09-1930-zidane-ultimo-partido'] = dict(files=['balon_oro.png'], scenes=[
    H('¡Expulsado en el último partido de su carrera!', V(("¡Le expulsaron...", 10, 30), ("en el último partido de su carrera!", 12, 45, 'boing')), 'shock', 'red'),
    S('blue', V(("Final del Mundial dos mil seis: Francia contra Italia.", 0, 5)), [T('ALEMANIA 2006', 110), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Zidane, la estrella de Francia, se retiraba ese día.", 2, 10)), [T('ZIDANE', 150, 'white'), M('think', 860, 400, 0.5)], 2.8),
    S('orange', V(("Minuto ciento diez...", 2, 10), ("¡cabezazo en el pecho de Materazzi!", 10, 40, 'boing')), [B("110'", 600, 0.3, 190), P('¡ROJA!', 1000, 1.4, size=64)], 3.0),
    S('red', V(("Italia gana en los penaltis.", 2, 10), ("Y aun así... ¡Zidane fue elegido mejor jugador del Mundial!", 8, 30, 'whistle')), [I('balon_oro.png', 540, 760, 400, 0.6, wobble=5), T('BALÓN DE ORO', 110)], 3.6),
    FIN("¿Qué habrías hecho tú?")])
import os, shutil, json
for name, v in V_.items():
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    fs = set(v['files']) | {e['path'] for sc in v['scenes'] for e in sc.get('elements', []) if e.get('type') == 'image'}
    for fn in fs: shutil.copy(fn if os.path.exists(fn) else os.path.join(SRC, fn), d)
    json.dump({"music": "a", "music_vol": 0.2, "scenes": v['scenes']}, open(os.path.join(d, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V_))
