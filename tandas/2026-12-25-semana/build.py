import json, os, shutil
OUT = '/home/claude/tanda4/specs'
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
V_['2026-12-27-1400-messi-servilleta'] = dict(files=['servilleta.png'], scenes=[
    H('¡Messi fichó en una servilleta!', V(("¡El primer contrato de Messi...", 10, 30), ("se escribió en una servilleta!", 12, 45, 'boing')), 'shock', 'red', 'servilleta.png'),
    S('blue', V(("Año dos mil. Messi tenía trece años...", 0, 5), "y el Barça no se decidía."), [T('AÑO 2000'), B('13 AÑOS', 700), M('think', 860, 420, 0.4)], D),
    S('purple', V(("Su familia avisó: o firmaban...", 2, 10), ("o se iban a otro club.", 8, 25, 'pop')), [T('ULTIMÁTUM', 140, 'white'), P('¿FIRMAN O NO?', 620, 0.6), M('shock', 540, 560, 0.3)], D),
    S('orange', V(("En una comida, Carles Rexach cogió lo que tenía a mano...", 2, 10), ("¡una servilleta!", 12, 40, 'boing')), [T('¡SERVILLETA!'), I('servilleta.png', 540, 760, 520, 0.6, wobble=4)], 3.0),
    S('red', V(("Años después se subastó...", 0, 5), ("¡por casi novecientos mil euros!", 10, 35, 'whistle')), [B('890.000 €', 650, 0.5, 150), P('LA SERVILLETA MÁS CARA', 1000, 1.2, size=46), M('shock', 860, 400, 0.4)], D),
    FIN("¿La habrías firmado tú?")])
V_['2026-12-28-1400-gol-balon-de-playa'] = dict(files=['balon_playa.png'], scenes=[
    H('¡Un gol con un balón de playa!', V(("¡Este gol entró...", 10, 30), ("gracias a un balón de playa!", 12, 45, 'boing')), 'shock', 'orange', 'balon_playa.png'),
    S('blue', V(("Sunderland contra Liverpool, dos mil nueve.", 0, 5), "Alguien lanza un balón de playa al campo."), [T('2009'), I('balon_playa.png', 540, 760, 360, 0.8, wobble=8)], D),
    S('purple', V(("Chuta Darren Bent...", 4, 15), ("¡y su disparo choca con el de playa!", 10, 35, 'boing')), [T('¡CHOCA!', 160, 'white'), I('balon_playa.png', 640, 860, 220, 0.2), dict(type='path', points=[[200, 1150], [560, 880], [330, 700]], t=0.4, dur=1.1, color='yellow', width=14)], 2.8),
    S('orange', V(("El portero se despista...", 2, 10), ("¡y entra!", 12, 45, 'whistle')), [T('¡GOL!', 200), M('shock', 540, 560, 0.3)], 2.2),
    S('red', V(("El árbitro lo dio por bueno, pero no valía.", 2, 10), ("¡Y a él lo bajaron una semana a segunda!", 8, 30, 'pop')), [B('NO VALÍA', 620, 0.3, 150), P('ÁRBITRO CASTIGADO', 1000, 1.4, size=50), M('think', 860, 400, 0.4)], 3.0),
    FIN("¿Lo habrías anulado tú?")])
V_['2026-12-29-1400-149-autogoles'] = dict(files=[], scenes=[
    H('¡Perdieron 149-0 a propósito!', V(("¡Perdieron ciento cuarenta y nueve a cero...", 10, 30), ("a propósito!", 12, 45, 'boing')), 'shock', 'red'),
    S('blue', V(("Madagascar, dos mil dos.", 0, 5), "El Emyrne se queda sin título tras un penalti polémico."), [T('MADAGASCAR', 120), B('2002', 700), M('think', 860, 420, 0.4)], 3.0),
    S('purple', V(("En el siguiente partido decidieron protestar...", 2, 10), ("¡a lo grande!", 10, 35, 'pop')), [T('¿PROTESTA?', 150, 'white'), M('shock', 540, 560, 0.3)], D),
    S('orange', V(("¡Metiéndose goles en propia puerta!", 10, 35, 'boing'), "Uno tras otro, en cada saque de centro."), [B('149', 640, 0.3, 230), P('AUTOGOLES', 1000, 0.8, size=60)], 3.0),
    S('red', V(("El rival, mirando sin saber qué hacer.", 2, 10), ("Y al entrenador le cayeron tres años de sanción.", 6, 25, 'whistle')), [B('3 AÑOS', 640, 0.6, 170), P('DE SANCIÓN', 1000, 1.4, size=56), M('think', 860, 400, 0.4)], 3.0),
    FIN("¿Qué te parece la protesta?")])
V_['2026-12-30-1400-perro-salvo-mundial'] = dict(files=['trofeo.png'], scenes=[
    H('¡Un perro salvó el Mundial!', V(("¡Un perro...", 8, 30), ("salvó el Mundial!", 12, 45, 'boing')), 'shock', 'blue', 'trofeo.png'),
    S('blue', V(("Inglaterra, mil novecientos sesenta y seis.", 0, 5), ("Meses antes del Mundial, ¡roban la copa!", 8, 30, 'boing')), [T('1966'), I('trofeo.png', 540, 760, 420, 0.4), P('¡ROBADA!', 1100, 1.6)], 3.0),
    S('purple', V(("Una semana sin rastro.", 0, 5), "La policía, desesperada."), [T('7 DÍAS', 150, 'white'), M('think', 540, 560, 0.3)], 2.4),
    S('orange', V(("Hasta que un perro, Pickles, olfatea un paquete bajo un seto...", 2, 10)), [T('PICKLES'), P('OLFATEA UN PAQUETE', 620, 0.8, size=50), M('point', 860, 420, 0.4)], 3.0),
    S('red', V(("¡Era la copa, envuelta en periódico!", 10, 35, 'whistle'), ("Inglaterra ganó ese Mundial... y Pickles fue a la fiesta.", 6, 25)), [T('¡LA COPA!'), I('trofeo.png', 540, 760, 420, 0.3, wobble=5), P('INVITADO A LA FIESTA', 1100, 1.8, size=48)], 3.4),
    FIN("¿Conocías a Pickles?")])
V_['2026-12-31-1400-maradona-cuatro-minutos'] = dict(files=[], scenes=[
    H('¡Los dos goles más famosos en 4 minutos!', V(("¡Los dos goles más famosos de la historia...", 10, 30), ("en cuatro minutos!", 12, 45, 'boing')), 'shock', 'purple'),
    S('blue', V(("México ochenta y seis. Argentina contra Inglaterra.", 0, 5)), [T('MÉXICO 86'), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Minuto cincuenta y uno: Maradona marca...", 2, 10), ("¡con la mano!", 10, 40, 'boing')), [B("51'", 620, 0.3, 200), P('LA MANO DE DIOS', 1000, 1.2, size=54)], D),
    S('orange', V(("Minuto cincuenta y cinco: sale desde su campo...", 2, 10), ("¡y se va de medio equipo!", 10, 35, 'whistle')), [B("55'", 520, 0.3, 170), dict(type='path', points=[[180, 1250], [420, 1080], [300, 900], [620, 780], [520, 620], [880, 500]], t=0.6, dur=1.6, color='yellow', width=14)], 3.0),
    S('red', V(("El gol del siglo.", 4, 15), ("¡El más polémico y el más bonito, del mismo jugador y el mismo día!", 8, 30, 'pop')), [T('GOL DEL SIGLO', 120), M('shock', 540, 560, 0.3)], 3.2),
    FIN("¿Con cuál te quedas?")])
V_['2027-01-01-1400-pele-gol-mil'] = dict(files=['porteria_frente.png'], scenes=[
    H('¡El gol 1000 de Pelé fue de penalti!', V(("¡El gol mil de Pelé...", 10, 30), ("fue de penalti!", 12, 45, 'boing')), 'shock', 'blue', 'porteria_frente.png'),
    S('blue', V(("Mil novecientos sesenta y nueve. Maracaná.", 0, 5)), [T('MARACANÁ'), B('1969', 700), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Le faltaba uno para llegar a mil...", 2, 10), "y más de sesenta y cinco mil personas mirando."), [B('65.000', 640, 0.3, 170), P('ESPERANDO', 1000, 1.0, size=56)], 3.0),
    S('orange', V(("Le hacen penalti...", 2, 10), ("¡y lo marca!", 12, 45, 'whistle')), [T('¡GOL 1000!', 150), I('porteria_frente.png', 540, 780, 380, 0.4)], D),
    S('red', V(("Ese mismo día, el Apolo doce aterrizaba en la Luna...", 2, 10), ("¡y Brasil solo miraba a Pelé!", 8, 30, 'pop')), [T('Y LA LUNA...', 130, 'white'), M('think', 540, 560, 0.3)], 3.2),
    FIN("¡Feliz año! ¿Sabías esto?")])
V_['2027-01-01-1800-portero-131-goles'] = dict(files=['porteria_frente.png'], scenes=[
    H('¡Un portero con 131 goles!', V(("¡Un portero...", 8, 30), ("con más de ciento treinta goles!", 12, 45, 'boing')), 'shock', 'orange', 'porteria_frente.png'),
    S('blue', V(("Rogério Ceni, portero del São Paulo.", 0, 5)), [T('ROGÉRIO CENI', 110), M('point', 860, 420, 0.4)], D),
    S('purple', V(("Tiraba las faltas...", 2, 10), ("¡y los penaltis de su equipo!", 8, 30, 'pop')), [P('FALTAS Y PENALTIS', 620, 0.4, size=54), M('wave', 540, 560, 0.3)], D),
    S('orange', V(("Ciento treinta y un goles, según su club.", 2, 10), ("¡Más que muchos delanteros!", 10, 35, 'boing')), [B('131', 640, 0.3, 230), P('GOLES', 1000, 0.8, size=60)], 3.0),
    S('red', V(("En dos mil cinco marcó veintiuno...", 2, 10), ("¡y fue el máximo goleador de su equipo!", 8, 30, 'whistle')), [B('21', 620, 0.3, 200), P('MÁXIMO GOLEADOR', 1000, 1.2, size=54), M('shock', 860, 400, 0.4)], 3.0),
    FIN("¿Tu portero tira las faltas?")])
V_['2026-12-29-1930-gol-fantasma'] = dict(files=['red_agujero.png'], scenes=[
    H('¡Un gol que entró por un agujero!', V(("¡Este gol entró...", 10, 30), ("por un agujero!", 12, 45, 'boing')), 'shock', 'purple', 'red_agujero.png'),
    S('blue', V(("Bundesliga, dos mil trece. Kießling remata de cabeza...", 0, 5), ("¡fuera!", 8, 30, 'pop')), [T('2013'), P('¡FUERA!', 620, 1.4), M('think', 860, 420, 0.4)], 2.8),
    S('purple', V(("Pero el balón aparece...", 2, 10), ("¡dentro de la portería!", 10, 40, 'boing')), [T('¿¿DENTRO??', 150, 'white'), M('shock', 540, 560, 0.3)], D),
    S('orange', V(("La red tenía un agujero en el lateral...", 2, 10), ("¡y se coló por ahí!", 10, 35, 'whistle')), [T('¡UN AGUJERO!', 130), I('red_agujero.png', 540, 780, 420, 0.4)], 3.0),
    S('red', V(("El árbitro dio el gol y el partido no se repitió.", 2, 10), ("Lo llaman el gol fantasma.", 6, 25)), [T('GOL FANTASMA', 120), M('think', 540, 560, 0.3)], 3.2),
    FIN("¿Tú lo habrías dado?")])
V_['2026-12-30-1930-roja-dos-segundos'] = dict(files=['tarjetas.png'], scenes=[
    H('¡Expulsado a los 2 segundos!', V(("¡Expulsado...", 8, 30), ("a los dos segundos!", 12, 45, 'boing')), 'shock', 'red', 'tarjetas.png'),
    S('blue', V(("Inglaterra, año dos mil. Liga amateur de domingo.", 0, 5)), [T('AÑO 2000'), P('LIGA AMATEUR', 620, 0.6), M('point', 860, 420, 0.4)], D),
    S('purple', V(("El árbitro pita el inicio...", 2, 10), ("¡fortísimo!", 12, 45, 'whistle')), [T('¡PIIIII!', 170, 'white'), M('shock', 540, 560, 0.3)], 2.2),
    S('orange', V(("Lee Todd, que estaba al lado, suelta una palabrota quejándose del pitido.", 4, 15)), [T('¡PALABROTA!', 130), M('think', 860, 420, 0.4)], 3.0),
    S('red', V(("Roja directa.", 6, 25, 'boing'), ("¡Y ni había tocado el balón!", 10, 35)), [B('2 SEG', 600, 0.3, 190), I('tarjetas.png', 540, 1000, 300, 0.5)], 2.8),
    FIN("¿Era para roja?")])
V_['2026-12-31-1930-tanda-48-penaltis'] = dict(files=[], scenes=[
    H('¡Una tanda de 48 penaltis!', V(("¡Una tanda de penaltis...", 10, 30), ("de cuarenta y ocho lanzamientos!", 12, 45, 'boing')), 'shock', 'blue'),
    S('blue', V(("Copa de Namibia, dos mil cinco. Empate a dos.", 0, 5)), [T('NAMIBIA 2005', 110), B('2-2', 700), M('think', 860, 420, 0.4)], D),
    S('purple', V(("Penalti... y otro... y otro...", 2, 10), ("¡y otro!", 10, 40, 'pop')), [B('48', 640, 0.3, 230), P('PENALTIS', 1000, 1.0, size=60)], D),
    S('orange', V(("Ganó el KK Palace, diecisiete a dieciséis.", 2, 10), ("¡Y fallaron quince!", 10, 35, 'boing')), [B('17-16', 600, 0.3, 190), P('15 FALLOS', 1000, 1.4, size=56)], 2.8),
    S('red', V(("Fue récord del mundo...", 2, 10), ("hasta que dos equipos ingleses llegaron a cincuenta y cuatro.", 6, 25, 'whistle')), [B('54', 620, 1.4, 220), M('shock', 860, 400, 0.4)], 3.2),
    FIN("¿Tú marcas los penaltis?")])
V_['2027-01-01-1930-balon-toca-arbitro'] = dict(files=[], scenes=[
    H('¿Y si el balón toca al árbitro y entra?', V(("¿Y si el balón toca al árbitro...", 8, 30), ("y entra?", 12, 45, 'boing')), 'think', 'orange'),
    S('blue', V(("Antes, el árbitro era como un poste:", 0, 5), "si rebotaba en él, el juego seguía."), [T('COMO UN POSTE', 110), M('point', 860, 420, 0.4)], 3.0),
    S('purple', V(("Pero en dos mil diecinueve...", 2, 10), ("¡cambió la regla!", 10, 35, 'pop')), [T('2019', 160, 'white'), P('REGLA NUEVA', 620, 0.8, size=56)], D),
    S('orange', V(("Si toca al árbitro y entra, o cambia la posesión...", 2, 10), ("¡se para el juego!", 10, 35, 'whistle')), [T('SE PARA', 150), M('shock', 540, 560, 0.3)], 3.0),
    S('red', V(("Se reanuda con balón a tierra.", 2, 10), ("¡Y el gol no vale!", 10, 40, 'boing')), [P('BALÓN A TIERRA', 600, 0.3, size=58), T('¡ANULADO!', 140, 'yellow', 900, 1.2)], 2.8),
    FIN("¿Lo sabías?")])
import os, shutil, json
for name, v in V_.items():
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    for fn in v['files']:
        p = fn if os.path.exists(fn) else os.path.join(SRC, fn)
        shutil.copy(p, d)
    json.dump({"music": "a", "music_vol": 0.2, "scenes": v['scenes']}, open(os.path.join(d, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V_))
