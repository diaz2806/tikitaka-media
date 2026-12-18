import json, os, shutil
OUT = '/home/claude/tanda/specs'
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

V_ = {}
# 1 · Tarjetas y el semáforo
V_['2026-12-19-1800-tarjetas-semaforo'] = dict(files=['tarjetas.png', 'semaforo.png'], scenes=[
    cover('¿De dónde salen las tarjetas?', None, 'think', '¿De dónde salen las tarjetas amarillas y rojas?'),
    S('blue', V(("Mundial de mil novecientos sesenta y seis...", -8, -10), ("¡un caos!", 10, 35), "Los jugadores no entendían al árbitro: cada uno hablaba un idioma."),
      [B('1966', 560), P('NADIE SE ENTENDÍA', 1060, 1.6), M('shock', 860, 420, 0.4)], 5.5),
    S('purple', V(("Resulta que un árbitro inglés, Ken Aston, volvía en coche a casa...", 0, 0), ("y se paró en un semáforo.", -4, -10)),
      [T('KEN ASTON', 130, 'white', 240), I('semaforo.png', 540, 720, 520, 0.8), M('think', 860, 420, 0.4)], 5.5),
    S('orange', V(("Y pensó:", -6, -10), ("¡amarillo, cuidado!", 10, 35), ("¡Rojo, a la calle!", 12, 45, 'boing')),
      [I('tarjetas.png', 540, 700, 440, 0.4, wobble=4), P('AMARILLO = CUIDADO', 1020, 1.2, bg='yellow'), P('ROJO = FUERA', 1160, 2.4)], 5.0),
    S('red', V(("Las tarjetas se estrenaron en el Mundial de mil novecientos setenta.", 2, 10), ("Y ojo, que en ese Mundial... ¡no se sacó ni una roja!", 8, 35, 'whistle')),
      [B('1970', 520), P('¡NI UNA ROJA!', 1020, 2.4), M('point', 200, 420, 0.4, flip=True)], 6.0),
    CTA])
# 2 · El penalti lo inventó un portero
V_['2026-12-20-1800-penalti-inventor'] = dict(files=['porteria_frente.png'], scenes=[
    cover('¿Quién inventó el penalti?', None, 'think', '¿Sabías que el penalti lo inventó un portero?'),
    S('blue', V(("Antes, si te hacían falta delante de la portería...", -6, -10), ("¡no pasaba casi nada!", 10, 35), "Los defensas paraban los goles a patadas, y punto."),
      [T('ANTES...', 130, 'yellow', 240), P('FALTAS SIN CASTIGO', 1050, 1.4), M('shock', 860, 420, 0.4)], 5.5),
    S('purple', V(("Hasta que un portero irlandés, William McCrum, dijo: basta.", 2, 10), ("Y propuso un tiro directo desde cerca... ¡contra él mismo!", 8, 35, 'boing')),
      [T('WILLIAM McCRUM', 110, 'white', 240), P('PORTERO IRLANDÉS', 560, 0.8, bg='yellow'), M('point', 200, 430, 0.4, flip=True)], 6.0),
    S('green', V(("Al principio se rieron de él.", -4, -15), ("Pero en mil ochocientos noventa y uno, ¡el penalti entró en las reglas!", 10, 35, 'whistle')),
      [B('1891', 600), I('porteria_frente.png', 540, 1060, 300, 1.6), M('wave', 860, 400, 0.4)], 5.5),
    CTA])
# 3 · Te enseña: penaltis
V_['2026-12-20-1930-te-ensena-penaltis'] = dict(files=['porteria_frente.png', 'balon_centro.png', 'carrera.png'], scenes=[
    cover('¿Cómo tirar un penalti?', None, 'point', '¿Quieres tirar los penaltis como un profesional?'),
    S('blue', V(("Lo primero: decide el lado antes de chutar...", -4, 0), ("¡y no cambies de idea!", 10, 35), "Las dudas de última hora son las que fallan."),
      [T('DECIDE ANTES', 120, 'yellow', 220), I('porteria_frente.png', 540, 700, 380, 0.4), P('Y NO CAMBIES', 1080, 1.6)], 5.5),
    S('purple', V(("Busca los lados, cerca de los palos.", 2, 10), "Por el centro, el portero solo tiene que quedarse quieto."),
      [T('A LOS LADOS', 130, 'white', 220), I('porteria_frente.png', 540, 700, 380, 0),
       dict(type='path', points=[[540, 1180], [440, 900], [230, 620]], t=0.6, dur=1.2, color='yellow', width=12)], 5.0),
    S('orange', V(("Para colocarla, golpea con el interior del pie.", 0, 10), ("Es más preciso que el empeine.", -2, 0)),
      [T('INTERIOR DEL PIE', 110, 'white', 240), P('MÁS PRECISIÓN', 560, 0.9, bg='yellow'), M('wave', 540, 520, 0.4)], 4.8),
    S('green', V(("Y el pie de apoyo, apuntando hacia donde quieres tirar.", 2, 10), ("¡Tu cuerpo le dice al balón adónde ir!", 8, 30, 'pop')),
      [T('PIE DE APOYO', 120, 'yellow', 220), I('carrera.png', 540, 720, 640, 0.3), M('point', 880, 380, 0.6)], 5.0),
    CTA_T])
# 4 · Gol de saque de banda
V_['2026-12-21-1800-saque-de-banda'] = dict(files=[], scenes=[
    cover('¿Vale un gol de saque de banda?', None, 'think', '¿Vale un gol directo de saque de banda?'),
    S('blue', V(("Imagínate que sacas de banda...", -6, -10), ("¡y la metes directa en la portería!", 10, 35), ("¿Gol?", 0, 50)),
      [T('¿GOL?', 170, 'yellow', 300), M('think', 540, 620, 0.3)], 4.6),
    S('red', V(("¡Pues no!", 10, 40, 'boing'), "Las reglas lo dicen claro: de saque de banda no se puede marcar directamente."),
      [T('¡NO VALE!', 170, 'white', 300), P('REGLA 15', 600, 1.2, bg='yellow'), M('shock', 540, 560, 0.3)], 5.0),
    S('purple', V(("Si entra en la portería rival, saque de puerta.", 2, 10), ("Y si te la metes en la tuya...", -4, -10), ("¡córner para el rival!", 10, 35, 'whistle')),
      [P('PORTERÍA RIVAL: SAQUE DE PUERTA', 520, 0.6, size=42, bg='yellow'), P('TU PORTERÍA: CÓRNER', 760, 2.4, size=50), M('point', 540, 560, 0.3)], 6.0),
    CTA])
# 5 · ¿Por qué hablo así?
V_['2026-12-21-1930-por-que-hablo-asi'] = dict(files=[], scenes=[
    cover('¿Por qué hablo así?', None, 'think', 'Muchos me preguntáis... ¿por qué hablo así?'),
    S('purple', V(("Algunos decís que hablo como un Mii...", 0, 10), ("¡y tenéis razón!", 10, 40, 'boing')),
      [T('¿COMO UN MII?', 130, 'yellow', 300), M('shock', 540, 600, 0.3)], 4.6),
    S('blue', V(("Es que soy un balón.", 0, 10), ("Me pasan el día dando patadas...", -4, -10), ("¡y claro, se me ha puesto la voz así!", 10, 35)),
      [T('SOY UN BALÓN', 130, 'white', 300), P('¡MUCHAS PATADAS!', 640, 1.8), M('think', 540, 560, 0.3)], 5.5),
    S('orange', V(("Yo creo que soy primo lejano de los Mii.", 2, 20), ("¡Pero yo sé mucho más de fútbol!", 10, 35, 'pop')),
      [T('PRIMO DE LOS MII', 110, 'yellow', 300), M('wave', 540, 600, 0.3)], 5.0),
    S('green', V(("Si te gusta mi voz, déjame un comentario...", 2, 15), ("¡y si no, también, que me hace gracia!", 8, 35)),
      [T('COMENTA 👇'.replace(' 👇', ''), 150, 'yellow', 300), P('¿TE GUSTA MI VOZ?', 560, 0.6), M('run', 540, 600, 0, y=1800, enter='run')], 5.0)])
# 6 · Portero marca de saque de puerta
V_['2026-12-22-1800-gol-saque-de-puerta'] = dict(files=['campo_falta.png'], scenes=[
    cover('¿Un portero puede marcar de saque de puerta?', None, 'think', '¿Puede un portero marcar gol de saque de puerta?'),
    S('blue', V(("Pues sí...", -4, 0), ("¡y vale!", 10, 40, 'boing'), "Las reglas permiten marcar directamente de saque de puerta."),
      [T('¡SÍ VALE!', 170, 'yellow', 300), P('REGLA 16', 600, 1.2, bg='yellow'), M('shock', 540, 560, 0.3)], 5.0),
    S('purple', V(("Eso sí, solo en la portería del rival.", 2, 10), ("En la tuya... ¡córner en contra!", 8, 30, 'whistle')),
      [P('PORTERÍA RIVAL: GOL', 520, 0.4, bg='yellow'), P('TU PORTERÍA: CÓRNER', 760, 1.8), M('point', 540, 560, 0.3)], 5.0),
    S('green', V(("Ha pasado de verdad, con porteros que tienen un cañón en la pierna.", 2, 10), ("¡Imagina la cara del otro portero!", 10, 35)),
      [T('¡GOLAZO!', 160, 'yellow', 260), M('shock', 540, 600, 0.3)], 5.0),
    CTA])
# 7 · Te enseña: chutar más fuerte
V_['2026-12-22-1930-te-ensena-chutar-fuerte'] = dict(files=['balon_centro.png', 'diana.png'], scenes=[
    cover('¿Cómo chutar más fuerte?', None, 'point', '¿Quieres chutar mucho más fuerte?'),
    S('blue', V(("El secreto no es correr más.", -4, 0), ("¡Es golpear con el empeine!", 10, 35), "La parte de los cordones de la bota."),
      [T('EL EMPEINE', 130, 'yellow', 220), P('LOS CORDONES', 1080, 1.4, bg='yellow'), M('think', 860, 420, 0.4)], 5.0),
    S('purple', V(("Tobillo firme y la punta del pie hacia abajo.", 2, 10), "Si el tobillo está flojo, la fuerza se pierde."),
      [T('TOBILLO FIRME', 120, 'white', 240), P('PUNTA HACIA ABAJO', 560, 0.9), M('wave', 540, 520, 0.4)], 4.8),
    S('green', V(("Golpea el balón por el centro.", 0, 10), ("Y el pie de apoyo al lado del balón, no detrás.", -2, 0)),
      [T('POR EL CENTRO', 120, 'yellow', 200), I('balon_centro.png', 540, 700, 480, 0.2), I('diana.png', 540, 700, 120, 1.0, wobble=6)], 5.0),
    S('orange', V(("Y no frenes la pierna:", -4, -10), ("¡acompaña el golpeo hacia la portería!", 10, 35, 'whistle')),
      [T('¡ACOMPAÑA!', 150, 'white', 260), dict(type='path', points=[[250, 1000], [500, 620], [880, 560]], t=0.9, dur=1.0, color='yellow', width=22, ball=False), M('shock', 540, 460, 0.4)], 4.8),
    CTA_T])
# 8 · Si revienta el balón
V_['2026-12-23-1800-balon-revienta'] = dict(files=['balon_roto.png'], scenes=[
    cover('¿Y si revienta el balón?', None, 'shock', '¿Qué pasa si el balón revienta en pleno partido?'),
    S('orange', V(("Imagina: chutas a puerta...", -4, -10), ("¡y el balón explota!", 12, 45, 'boing')),
      [I('balon_roto.png', 540, 700, 440, 0.6, wobble=4), M('shock', 860, 420, 0.4)], 4.5),
    S('blue', V(("Las reglas lo tienen previsto:", 0, 0), ("el árbitro para el juego...", -2, 0), "y se reanuda con un balón a tierra, con uno nuevo."),
      [T('BALÓN A TIERRA', 120, 'yellow', 260), P('REGLA 2', 560, 0.8, bg='yellow'), M('point', 200, 430, 0.4, flip=True)], 5.5),
    S('purple', V(("Y si el balón revienta justo cuando entraba...", -4, -10), ("¡no es gol!", 10, 40, 'whistle'), "Un balón roto no vale para marcar."),
      [T('¡NO ES GOL!', 160, 'white', 300), M('shock', 540, 560, 0.3)], 5.2),
    CTA])
# 9 · Duelo físico: el alto contra el bajito
V_['2026-12-23-1930-duelo-alto-vs-bajito'] = dict(files=['alto.png', 'bajo.png'], scenes=[
    cover('¿Alto o bajito?', None, 'think', '¿Quién gana: el jugador alto o el bajito?'),
    S('blue', V("A un lado, el gigante: piernas largas, zancada enorme.", ("Al otro, el bajito: rápido y escurridizo.", 6, 20)),
      [T('ALTO VS BAJITO', 120, 'yellow', 200), I('alto.png', 330, 820, 640, 0.3), I('bajo.png', 760, 920, 440, 0.9)], 5.0),
    S('purple', V(("El alto, con su zancada larga, recorre más campo con cada paso.", 2, 10), ("¡En carrera larga es un tren!", 10, 35, 'whistle')),
      [T('ZANCADA LARGA', 120, 'white', 220), I('alto.png', 540, 860, 680, 0.2), P('CARRERA LARGA', 1240, 1.6, bg='yellow')], 5.0),
    S('orange', V(("Pero el bajito tiene el centro de gravedad más cerca del suelo.", 0, 10), ("¡Por eso gira y frena más rápido!", 10, 35, 'boing')),
      [T('CENTRO DE GRAVEDAD', 100, 'white', 220), I('bajo.png', 540, 880, 480, 0.2), P('GIROS RÁPIDOS', 1240, 1.6)], 5.5),
    S('green', V(("En carrera larga suele ganar el alto...", 0, 10), ("y en el regate en corto, el bajito.", 4, 20), ("¿Tú cuál eres?", 6, 35, 'pop')),
      [T('¿TÚ CUÁL ERES?', 130, 'yellow', 300), M('think', 540, 560, 0.3)], 5.0),
    CTA])
# 10 · Dorsales
V_['2026-12-24-1800-dorsales'] = dict(files=['camiseta9.png', 'camiseta1.png'], scenes=[
    cover('¿Desde cuándo hay dorsales?', None, 'think', '¿Desde cuándo llevan número las camisetas?'),
    S('blue', V(("Al principio, las camisetas...", -6, -10), ("¡no llevaban número!", 10, 35), "Para saber quién era quién, había que conocer a los jugadores de vista."),
      [T('SIN NÚMERO', 140, 'yellow', 240), M('shock', 540, 580, 0.3)], 5.5),
    S('purple', V(("Hasta que en mil novecientos veintiocho, en Inglaterra, el Arsenal y el Chelsea...", 0, 10), ("¡salieron con números en la espalda!", 10, 35, 'whistle')),
      [B('1928', 520), I('camiseta9.png', 540, 1000, 380, 1.6), M('point', 200, 420, 0.4, flip=True)], 6.0),
    S('orange', V(("Pero a la liga inglesa no le gustó, y lo prohibió.", -2, -10), ("No fueron obligatorios hasta mil novecientos treinta y nueve.", 4, 20, 'boing')),
      [B('1939', 520), I('camiseta1.png', 540, 1000, 380, 1.4), M('think', 860, 420, 0.4)], 5.5),
    CTA])
# 11 · Kilómetros por partido
V_['2026-12-24-1930-km-por-partido'] = dict(files=['km.png'], scenes=[
    cover('¿Cuánto corre un futbolista?', None, 'run', '¿Cuántos kilómetros corre un futbolista en un partido?'),
    S('blue', V(("¿Uno? ¿Dos?", 6, 30), ("¡Muchos más!", 10, 40, 'boing'), "Un jugador de campo suele correr más de diez kilómetros por partido."),
      [I('km.png', 540, 720, 360, 0.6, wobble=3), M('shock', 860, 420, 0.4)], 5.5),
    S('purple', V(("Los centrocampistas son los que más corren,", 2, 10), ("porque van de área a área todo el partido.", 4, 20)),
      [T('LOS MEDIOS', 140, 'yellow', 260), P('DE ÁREA A ÁREA', 560, 0.8), M('run', 540, 600, 0.3)], 5.0),
    S('green', V(("Y el portero, el que menos...", -6, -15), ("¡pero ojo, que no para de moverse!", 8, 30, 'pop')),
      [T('¿Y EL PORTERO?', 130, 'white', 280), M('think', 540, 580, 0.3)], 4.6),
    CTA])
# 12 · El spray del árbitro
V_['2026-12-25-1800-spray-arbitro'] = dict(files=['spray.png'], scenes=[
    cover('¿Quién inventó el spray del árbitro?', None, 'think', '¿Quién inventó el spray del árbitro?'),
    S('blue', V(("Antes, en cada falta, la barrera se iba acercando...", -4, -10), ("¡pasito a pasito!", 10, 35)),
      [T('LA BARRERA', 140, 'yellow', 260), P('SE ACERCABA', 600, 1.4), M('shock', 540, 560, 0.3)], 4.8),
    S('purple', V(("En el año dos mil, un brasileño, Heine Allemagne, inventó una espuma...", 2, 10), ("¡que desaparece sola en un minuto!", 10, 35, 'boing')),
      [B('2000', 540), P('ESPUMA QUE DESAPARECE', 1000, 1.6, size=48, bg='yellow'), M('point', 200, 420, 0.4, flip=True)], 6.0),
    S('green', V(("Marca los nueve metros y quince centímetros que tiene que respetar la barrera.", 2, 10), ("Y en el Mundial de dos mil catorce, ¡lo vio todo el mundo!", 10, 35, 'whistle')),
      [I('spray.png', 540, 700, 420, 0.3), B('2014', 1120, 2.6, 120)], 6.5),
    CTA])
# 13 · Te enseña: control orientado
V_['2026-12-25-1930-te-ensena-control-orientado'] = dict(files=['carrera.png'], scenes=[
    cover('¿Qué es el control orientado?', None, 'point', '¿Quieres que no te roben el balón al recibir?'),
    S('blue', V(("Controlar el balón y dejarlo parado...", -4, -10), ("¡es regalárselo al rival!", 10, 35), "El truco es el control orientado."),
      [T('CONTROL ORIENTADO', 100, 'yellow', 240), M('think', 540, 580, 0.3)], 5.0),
    S('purple', V(("Antes de recibir, mira por encima del hombro.", 2, 10), ("¡Así sabes dónde está el rival!", 8, 30, 'pop')),
      [T('MIRA ANTES', 140, 'white', 240), P('POR ENCIMA DEL HOMBRO', 560, 0.8, size=48, bg='yellow'), M('point', 540, 540, 0.4)], 4.8),
    S('orange', V(("Y con el primer toque, lleva el balón al espacio libre,", 2, 10), ("lejos del rival.", -2, 0), ("¡Ganas un segundo enorme!", 10, 35, 'whistle')),
      [T('PRIMER TOQUE', 130, 'yellow', 220), dict(type='path', points=[[540, 1050], [560, 850], [830, 760]], t=0.8, dur=1.2, color='yellow', width=14), P('AL ESPACIO LIBRE', 1200, 2.2)], 5.5),
    S('green', V(("Abre el cuerpo y recibe con el pie más alejado del rival.", 2, 10)),
      [T('ABRE EL CUERPO', 120, 'white', 260), M('wave', 540, 560, 0.3)], 4.5),
    CTA_T])
# 14 · Mínimo siete jugadores
V_['2026-12-26-1800-minimo-siete'] = dict(files=[], scenes=[
    cover('¿Con cuántos se suspende un partido?', '7', 'think', '¿Con cuántos jugadores se suspende un partido?'),
    S('blue', V(("Si un equipo se queda con muy pocos jugadores...", -4, -10), ("¡el partido no puede seguir!", 10, 35)),
      [T('¿CUÁNTOS?', 160, 'yellow', 280), dict(type='icons', count=11, cols=6, y=640, t=0.6, colors=['red', 'red'])], 5.0),
    S('red', V(("La regla dice: menos de siete...", 0, 10), ("¡se acabó!", 12, 45, 'boing'), "No se puede empezar ni seguir con menos de siete por equipo."),
      [B('7', 600), P('REGLA 3', 1050, 1.8, bg='yellow'), M('shock', 860, 420, 0.4)], 5.5),
    S('green', V(("O sea, que un equipo puede jugar con cuatro menos...", 2, 10), ("¡pero ni uno más!", 10, 35, 'whistle')),
      [T('¡NI UNO MÁS!', 150, 'white', 300), M('point', 540, 560, 0.3)], 4.8),
    CTA])
# 15 · Lo que pesa el balón
V_['2026-12-26-1930-peso-del-balon'] = dict(files=['bascula.png'], scenes=[
    cover('¿Cuánto pesa un balón?', None, 'think', '¿Cuánto pesa un balón de fútbol?'),
    S('blue', V(("Parece ligero, ¿verdad?", 4, 25), "Pues las reglas dicen que tiene que pesar entre cuatrocientos diez y cuatrocientos cincuenta gramos."),
      [I('bascula.png', 540, 700, 420, 0.4), P('REGLA 2', 1060, 1.6, bg='yellow')], 6.0),
    S('purple', V(("Y medir entre sesenta y ocho y setenta centímetros de circunferencia.", 2, 10), ("¡Ni uno más!", 10, 35, 'pop')),
      [T('68-70 CM', 150, 'yellow', 300), M('wave', 540, 600, 0.3)], 5.0),
    S('orange', V(("Lo pesan antes de empezar el partido...", -4, -10), ("¡como si fuera un boxeador!", 10, 35, 'boing')),
      [T('¡COMO UN BOXEADOR!', 110, 'white', 300), M('shock', 540, 580, 0.3)], 4.8),
    CTA])

for name, v in V_.items():
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    for fn in v['files']: shutil.copy(os.path.join('/home/claude/tanda', fn), d)
    json.dump({"music": "a", "music_vol": 0.2, "scenes": v['scenes']}, open(os.path.join(d, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V_))
