import json, os, shutil
OUT = '/home/claude/tanda5/specs'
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
def FIN(q):
    return S('green', V((q, 6, 28), ("¡Soy Tikitaka! Síguenos para más.", 8, 25, 'pop')),
             [T('¡SÍGUENOS!', 150, 'yellow', 300), P('PARA MÁS HISTORIAS', 560, 0.4, size=52), M('run', 540, 600, 0, y=1800, enter='run')], 2.8)
D = 2.6

V_ = {}
V_['2027-01-02-1400-iniesta-minuto-116'] = dict(files=['cronometro.png'], scenes=[
    H('¡El gol que llegó en el minuto 116!', V(("¡El gol más importante de España...", 10, 30), ("llegó en el minuto ciento dieciséis!", 12, 45, 'boing')), 'shock', 'red', 'cronometro.png'),
    S('blue', V(("Final del Mundial, dos mil diez. España contra Holanda.", 0, 5)), [T('SUDÁFRICA 2010', 110), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Cero a cero... y prórroga.", 2, 10), ("¡Todo el mundo pensaba en los penaltis!", 8, 30, 'pop')), [B('0-0', 640, 0.3, 200), P('¿PENALTIS?', 1000, 1.2, size=56)], 2.8),
    S('orange', V(("Minuto ciento dieciséis: Cesc se la pone a Iniesta...", 2, 10), ("¡y gol!", 12, 45, 'whistle')), [B("116'", 620, 0.3, 200), I('cronometro.png', 540, 1050, 260, 0.6)], 3.0),
    S('red', V(("Faltaban cuatro minutos...", 2, 10), ("¡y España fue campeona del mundo por primera vez!", 8, 30, 'pop')), [T('¡CAMPEONES!', 140), I('trofeo.png', 540, 820, 380, 0.4, wobble=5)], 3.0),
    FIN("¿Dónde lo viste tú?")])
V_['2027-01-02-1930-portero-gol-cabeza'] = dict(files=[], scenes=[
    H('¡Un portero marcó de cabeza en el 95!', V(("¡Un portero marcó de cabeza...", 10, 30), ("en el minuto noventa y cinco!", 12, 45, 'boing')), 'shock', 'blue'),
    S('blue', V(("Mayo de dos mil veintiuno. El Liverpool necesita ganar sí o sí.", 0, 5)), [T('2021'), P('HAY QUE GANAR', 620, 0.6), M('think', 860, 420, 0.4)], 2.8),
    S('purple', V(("Uno a uno, último córner...", 2, 10), ("¡y sube hasta el portero, Alisson!", 8, 30, 'pop')), [B('1-1', 600, 0.3, 200), T('¡SUBE EL PORTERO!', 100, 'white', 1000, 1.0)], 2.8),
    S('orange', V(("Cabezazo...", 4, 20), ("¡y gol!", 12, 45, 'whistle')), [T('¡GOL!', 200), dict(type='path', points=[[200, 600], [520, 760], [880, 1000]], t=0.3, dur=0.8, color='yellow', width=14)], 2.2),
    S('red', V(("Fue el primer portero de la historia del Liverpool en marcar un gol.", 4, 15)), [T('EL PRIMERO', 140), P('EN 129 AÑOS', 620, 0.8, size=56), M('shock', 860, 400, 0.4)], 3.0),
    FIN("¿Tu portero sube a los córners?")])
V_['2027-01-03-1400-messi-91-goles'] = dict(files=[], scenes=[
    H('¡91 goles en un solo año!', V(("¡Noventa y un goles...", 10, 30), ("en un solo año!", 12, 45, 'boing')), 'shock', 'purple'),
    S('blue', V(("El récord era de Gerd Müller: ochenta y cinco goles en mil novecientos setenta y dos.", 0, 5)), [T('GERD MÜLLER', 110), B('85', 700, 0.6, 200)], 3.4),
    S('purple', V(("Cuarenta años sin que nadie se acercara...", 2, 10), ("¡hasta dos mil doce!", 10, 35, 'pop')), [T('40 AÑOS', 150, 'white'), M('think', 540, 560, 0.3)], 2.6),
    S('orange', V(("Messi marcó setenta y nueve con el Barça...", 2, 10), ("y doce con Argentina.", 6, 25, 'whistle')), [B('79', 560, 0.3, 180), B('12', 900, 1.2, 150)], 2.8),
    S('red', V(("Noventa y uno en total.", 6, 25, 'boing'), ("¡Y además dio veinticuatro asistencias!", 8, 30)), [B('91', 620, 0.2, 230), P('+24 ASISTENCIAS', 1000, 1.2, size=52), M('shock', 860, 400, 0.4)], 3.0),
    FIN("¿Alguien lo superará?")])
V_['2027-01-03-1930-gol-96-metros'] = dict(files=[], scenes=[
    H('¡Un gol desde 96 metros!', V(("¡Un gol...", 8, 30), ("desde noventa y seis metros!", 12, 45, 'boing')), 'shock', 'orange'),
    S('blue', V(("Enero de dos mil veintiuno, cuarta división inglesa.", 0, 5)), [T('2021'), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Tom King, portero del Newport, saca de puerta...", 2, 10), ("con el viento a favor.", 6, 25)), [T('SAQUE DE PUERTA', 100, 'white'), dict(type='path', points=[[120, 1250], [540, 450], [960, 1150]], t=0.5, dur=1.6, color='yellow', width=14)], 3.0),
    S('orange', V(("El balón bota en el área rival...", 2, 10), ("¡y supera al portero!", 10, 40, 'whistle')), [T('¡GOL!', 200), M('shock', 540, 560, 0.3)], 2.6),
    S('red', V(("Noventa y seis metros: récord Guinness...", 4, 15), ("¡y ni lo celebró!", 10, 35, 'pop')), [B('96 m', 620, 0.3, 200), P('RÉCORD GUINNESS', 1000, 1.0, size=52)], 3.0),
    FIN("¿Desde dónde has marcado tú?")])
V_['2027-01-04-1400-baggio-penalti'] = dict(files=[], scenes=[
    H('¡El penalti más triste de la historia!', V(("¡El penalti más triste...", 10, 30), ("de la historia!", 12, 45, 'boing')), 'think', 'blue'),
    S('blue', V(("Final del Mundial del noventa y cuatro. Brasil contra Italia.", 0, 5)), [T('USA 94'), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Cero a cero después de ciento veinte minutos...", 2, 10), ("¡primera final de un Mundial decidida en penaltis!", 8, 30, 'pop')), [B('0-0', 600, 0.3, 200), P('PENALTIS', 1000, 1.2, size=58)], 3.2),
    S('orange', V(("Le toca a Roberto Baggio, la estrella de Italia...", 2, 10), ("tiene que marcar.", 6, 25)), [T('BAGGIO', 150), M('think', 540, 560, 0.3)], 2.8),
    S('red', V(("Chuta...", 4, 20), ("¡y el balón se va por encima del larguero!", 8, 35, 'boing'), "Brasil, campeona."), [T('¡FUERA!', 170), dict(type='path', points=[[540, 1300], [560, 900], [600, 380]], t=0.6, dur=0.8, color='yellow', width=14)], 3.2),
    FIN("¿Lo recordabas?")])
V_['2027-01-04-1930-campeon-descendido'] = dict(files=['trofeo.png'], scenes=[
    H('¡Campeón un año y descendido al siguiente!', V(("¡Ganó la liga...", 10, 30), ("y al año siguiente bajó a segunda!", 12, 45, 'boing')), 'shock', 'red', 'trofeo.png'),
    S('blue', V(("Manchester City, mil novecientos treinta y siete:", 0, 5), "campeón de Inglaterra por primera vez."), [T('1937'), I('trofeo.png', 540, 780, 380, 0.4)], 3.0),
    S('purple', V(("Al año siguiente...", 2, 10), ("¡fue el equipo que más goles marcó!", 8, 30, 'pop')), [T('MÁXIMO GOLEADOR', 100, 'white'), B('80', 700, 0.8, 190)], 2.8),
    S('orange', V(("Pero acabó penúltimo...", 2, 10), ("¡y descendió!", 10, 40, 'boing')), [T('¡DESCENSO!', 150), M('shock', 540, 560, 0.3)], 2.4),
    S('red', V(("Es el único campeón inglés que ha bajado justo al año siguiente.", 4, 15)), [T('EL ÚNICO', 150), M('think', 860, 400, 0.4)], 3.0),
    FIN("¿Conocías esta historia?")])
V_['2027-01-05-1400-cristiano-cinco-mundiales'] = dict(files=['trofeo.png'], scenes=[
    H('¡El único que ha marcado en 5 Mundiales!', V(("¡El único jugador...", 10, 30), ("que ha marcado en cinco Mundiales!", 12, 45, 'boing')), 'shock', 'purple', 'trofeo.png'),
    S('blue', V(("Pelé, Klose y Seeler se quedaron en cuatro.", 0, 5)), [T('SE QUEDARON EN 4', 100), M('think', 860, 420, 0.4)], 2.8),
    S('purple', V(("Dos mil seis, diez, catorce, dieciocho...", 2, 10)), [B('2006', 480, 0.2, 120), B('2010', 760, 0.6, 120), B('2014', 1040, 1.0, 120)], 2.8),
    S('orange', V(("Y en Catar dos mil veintidós, de penalti contra Ghana...", 2, 10), ("¡Cristiano marca otra vez!", 10, 35, 'whistle')), [T('CATAR 2022', 120), P('¡GOL!', 620, 1.4, size=60)], 3.0),
    S('red', V(("Cinco Mundiales seguidos marcando.", 4, 15), ("¡Nadie lo había hecho antes!", 10, 35, 'pop')), [B('5', 620, 0.3, 240), P('MUNDIALES', 1000, 0.8, size=58), M('shock', 860, 400, 0.4)], 3.0),
    FIN("¿Lo hará en un sexto?")])
V_['2027-01-05-1930-portero-balon-de-oro'] = dict(files=['balon_oro.png'], scenes=[
    H('¡Solo un portero ha ganado el Balón de Oro!', V(("¡Solo un portero...", 10, 30), ("ha ganado el Balón de Oro!", 12, 45, 'boing')), 'shock', 'blue', 'balon_oro.png'),
    S('blue', V(("Mil novecientos sesenta y tres.", 0, 5), "Lev Yashin, portero soviético."), [T('1963'), M('point', 860, 420, 0.4)], 2.6),
    S('purple', V(("Vestía siempre de negro...", 2, 10), ("¡le llamaban la Araña Negra!", 10, 35, 'pop')), [T('LA ARAÑA NEGRA', 110, 'white'), M('shock', 540, 560, 0.3)], 2.8),
    S('orange', V(("Ganó el Balón de Oro por delante de grandes delanteros.", 2, 10)), [I('balon_oro.png', 540, 760, 420, 0.3, wobble=5), T('¡BALÓN DE ORO!', 120)], 3.0),
    S('red', V(("Desde entonces, ningún portero lo ha vuelto a ganar.", 4, 15), ("¡Hoy el premio al mejor portero lleva su nombre!", 8, 30, 'whistle')), [T('NINGUNO MÁS', 130), P('PREMIO YASHIN', 620, 1.6, size=52)], 3.4),
    FIN("¿Qué portero se lo merecería?")])
import os, shutil, json
for name, v in V_.items():
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    fs = set(v['files']) | {e['path'] for sc in v['scenes'] for e in sc.get('elements', []) if e.get('type') == 'image'}
    for fn in fs: shutil.copy(fn if os.path.exists(fn) else os.path.join(SRC, fn), d)
    json.dump({"music": "a", "music_vol": 0.2, "scenes": v['scenes']}, open(os.path.join(d, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V_))
