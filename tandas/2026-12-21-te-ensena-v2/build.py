import json, os, sys
sys.path.insert(0, '/home/claude/tanda2')
OUT = '/home/claude/tanda3/specs'
def T(text, size=120, color='yellow', y=200, t=0, **k): return dict(type='title', text=text, size=size, color=color, y=y, t=t, **k)
def P(text, y=1080, t=1.0, bg='red', size=54, **k): return dict(type='pill', text=text, y=y, t=t, bg=bg, size=size, **k)
def M(pose, x=860, h=430, t=0.4, **k): return dict(type='mascot', pose=pose, x=x, y=k.pop('y', 1880), h=h, t=t, **k)
def S(bg, voice, els, dur=2.6, **k): return dict(bg=bg, voice=voice, elements=els, min_dur=dur, **k)
def V(*segs):
    out = []
    for s in segs:
        if isinstance(s, str): s = (s, 0, 0, None)
        t, r, p, fx = (list(s) + [0, 0, None])[:4]
        d = {"t": t, "rate": r, "pitch": p}
        if fx: d["fx"] = fx
        out.append(d)
    return out
def H(text, voice, pose='point', bg='red'):
    return {"hook": text, "pose": pose, "bg": bg, "min_dur": 2.2, "voice": voice, "sub_y": 1150}
def CTA(nxt=None):
    v = [("¡Guárdalo!", 8, 25)]
    v.append((f"Y sígueme: el próximo truco, {nxt}." if nxt else "Y sígueme para más trucos.", 6, 20, 'pop'))
    els = [T('¡GUÁRDALO!', 150, 'yellow', 300), P(f'PRÓXIMO: {nxt.upper()}' if nxt else 'SÍGUEME PARA MÁS TRUCOS', 560, 0.6, size=46),
           M('run', 540, 600, 0, y=1800, enter='run')]
    return S('green', V(*v), els, 3.4, sub_y=1110)
PIT = dict(type='pitch', x=540, y=830, w=820, h=820, t=0)

V_ = {}
V_['2026-12-22-1400-te-ensena-parar-penaltis'] = dict(
  hook=H('¡Así se para un penalti!', V(("¡Ayer, a tirarlos...", 10, 30), ("hoy, a pararlos!", 12, 45, 'boing'))),
  tt=H('¿Los porteros adivinan los penaltis?', V(("¿Los porteros adivinan los penaltis...", 8, 30), ("o hay truco?", 12, 45, 'boing')), 'think', 'purple'),
  scenes=[
    S('blue', V(("Uno: espera.", 2, 15), ("¡Si te tiras antes, te la cambian de lado!", 10, 35, 'boing')),
      [T('ESPERA'), dict(PIT, players=[dict(x=0.5, y=0.08, team='gk', t=0.1, to=[0.22, 0.09], move_t=0.6, move_dur=0.5), dict(x=0.5, y=0.42, team='b', t=0.1)],
                         ball=dict(x=0.5, y=0.36, t=0.1, to=[0.78, 0.04], move_t=1.3, move_dur=0.5),
                         arrows=[dict(points=[[0.5, 0.36], [0.78, 0.06]], t=1.3, dur=0.5, dashed=True)])]),
    S('purple', V(("Dos: mira su pie de apoyo.", 2, 10), ("¡Apunta adonde va a ir el balón!", 10, 35, 'pop')),
      [T('PIE DE APOYO', 120, 'white'), dict(type='boot', x=540, y=820, scale=0.85, zone='punta', rot=-25, t=0.1),
       dict(type='path', points=[[470, 560], [380, 460], [250, 400]], t=1.2, dur=0.8, color='yellow', width=14, ball=False)]),
    S('orange', V(("Tres: hazte grande...", 2, 15), ("¡y tírate hacia delante, no hacia atrás!", 10, 35, 'whistle')),
      [T('HACIA DELANTE'), dict(PIT, players=[dict(x=0.5, y=0.08, team='gk', t=0.1, to=[0.3, 0.17], move_t=1.2, move_dur=0.6)],
                                arrows=[dict(points=[[0.5, 0.09], [0.38, 0.12], [0.3, 0.17]], t=1.0, dur=0.6)])]),
    CTA('chutar más fuerte')])
V_['2026-12-22-1930-te-ensena-chutar-fuerte'] = dict(
  hook=H('¡Así se chuta fuerte de verdad!', V(("¡Así se chuta fuerte...", 10, 30), ("de verdad!", 12, 45, 'boing'))),
  tt=H('¿Por qué tu chut no tiene fuerza?', V(("¿Por qué tu chut no tiene fuerza?", 8, 35, 'boing')), 'think', 'purple'),
  scenes=[
    S('blue', V(("Uno: golpea con el empeine...", 2, 10), ("¡los cordones de la bota!", 10, 35, 'pop')),
      [T('EL EMPEINE'), dict(type='boot', x=540, y=860, scale=0.9, zone='empeine', t=0.1)]),
    S('purple', V(("Dos: tobillo firme y la punta hacia abajo.", 2, 10), ("¡Si está flojo, se pierde la fuerza!", 8, 30)),
      [T('TOBILLO FIRME', 120, 'white'), dict(type='boot', x=540, y=860, scale=0.9, zone='punta', rot=35, t=0.1), P('PUNTA HACIA ABAJO', 370, 1.0, bg='yellow', size=50)]),
    S('orange', V(("Tres: pie de apoyo al lado del balón...", 2, 10), ("¡y acompaña el golpeo!", 10, 35, 'whistle')),
      [T('ACOMPAÑA'), dict(PIT, players=[dict(x=0.42, y=0.78, team='a', t=0.1), dict(x=0.5, y=0.08, team='gk', t=0.1)],
                           ball=dict(x=0.5, y=0.74, t=0.1, to=[0.62, 0.04], move_t=1.1, move_dur=0.4),
                           arrows=[dict(points=[[0.5, 0.74], [0.62, 0.06]], t=1.1, dur=0.4)])]),
    CTA('la croqueta')])
V_['2026-12-23-1400-te-ensena-croqueta'] = dict(
  hook=H('¡El regate más fácil del mundo!', V(("¡El regate más fácil...", 10, 30), ("del mundo!", 12, 45, 'boing')), 'shock', 'orange'),
  tt=H('¿Sabes hacer la croqueta?', V(("¿Sabes hacer la croqueta?", 8, 35), ("¡Y no, no se come!", 12, 45, 'boing')), 'think', 'purple'),
  scenes=[
    S('blue', V(("La croqueta: el balón, de un pie al otro...", 2, 10), ("¡rapidísimo!", 12, 40, 'pop')),
      [T('LA CROQUETA'), dict(type='boot', x=330, y=860, scale=0.75, zone='exterior', t=0.1), dict(type='boot', x=750, y=860, scale=0.75, zone='interior', t=0.1),
       dict(type='path', points=[[430, 900], [540, 840], [650, 900]], t=0.9, dur=0.6, color='yellow', width=12)]),
    S('purple', V(("Cuando el rival se lance...", -2, 0), ("¡toc, toc, y fuera!", 12, 45, 'boing')),
      [T('TOC... TOC', 140, 'white'), dict(PIT, goal=False, players=[dict(x=0.5, y=0.3, team='b', t=0.1, to=[0.5, 0.46], move_t=0.4, move_dur=0.5),
                                                              dict(x=0.5, y=0.66, team='a', t=0.1, to=[0.72, 0.28], move_t=1.3, move_dur=0.8)],
                                       ball=dict(x=0.5, y=0.58, t=0.1, to=[0.7, 0.36], move_t=1.0, move_dur=0.8),
                                       arrows=[dict(points=[[0.5, 0.58], [0.66, 0.56], [0.7, 0.36]], t=1.0, dur=0.8)])], 3.0),
    S('orange', V(("Practícalo despacio...", -2, 0), ("¡y luego, cada vez más rápido!", 10, 35, 'whistle')),
      [T('DESPACIO...'), P('¡Y LUEGO RÁPIDO!', 560, 1.0, size=56), M('run', 540, 560, 0.3)]),
    CTA('cabecear bien')])
V_['2026-12-25-1400-te-ensena-cabecear'] = dict(
  hook=H('¡Si cabeceas así, te va a doler!', V(("¡Si cabeceas con la coronilla...", 10, 30), ("te va a doler!", 12, 45, 'boing')), 'shock', 'purple'),
  tt=H('¿Cierras los ojos al cabecear?', V(("¿Cierras los ojos al cabecear?", 8, 35), ("¡Error!", 12, 45, 'boing')), 'think', 'red'),
  scenes=[
    S('blue', V(("Uno: con la frente.", 2, 10), ("¡Es la parte más dura y plana!", 10, 35, 'pop')),
      [T('CON LA FRENTE'), dict(type='head', x=500, y=840, scale=1.0, t=0.1)]),
    S('purple', V(("Dos: ojos abiertos y cuello firme.", 2, 10), ("¡Ve tú a por el balón!", 10, 35, 'pop')),
      [T('OJOS ABIERTOS', 120, 'white'), dict(type='head', x=440, y=860, scale=0.9, t=0.1),
       dict(type='path', points=[[1000, 540], [820, 640], [640, 720]], t=0.8, dur=0.8, color='yellow', width=10)]),
    S('orange', V(("Tres: para marcar, ¡hacia abajo!", 6, 25), ("Un balón que bota es lo peor para el portero.", 2, 10, 'whistle')),
      [T('HACIA ABAJO'), dict(PIT, players=[dict(x=0.66, y=0.36, team='a', t=0.1), dict(x=0.5, y=0.08, team='gk', t=0.1)],
                              ball=dict(x=0.64, y=0.32, t=0.1, to=[0.4, 0.05], move_t=1.0, move_dur=0.8),
                              arrows=[dict(points=[[0.64, 0.32], [0.48, 0.22], [0.4, 0.06]], t=1.0, dur=0.8, dashed=True)])], 3.0),
    CTA('el control orientado')])
V_['2026-12-25-1930-te-ensena-control-orientado'] = dict(
  hook=H('¡El truco para que no te la roben!', V(("¡El truco para que no te roben...", 10, 30), ("el balón!", 12, 45, 'boing'))),
  tt=H('¿Por qué siempre te roban el balón?', V(("¿Por qué siempre te roban el balón?", 8, 35, 'boing')), 'think', 'purple'),
  scenes=[
    S('blue', V(("Uno: antes de recibir, mira por encima del hombro.", 2, 10), ("¡Así sabes dónde está el rival!", 8, 30, 'pop')),
      [T('MIRA ANTES'), dict(PIT, goal=False, players=[dict(x=0.45, y=0.6, team='a', t=0.1), dict(x=0.25, y=0.4, team='b', t=0.1, to=[0.35, 0.5], move_t=0.8, move_dur=0.8)],
                             ball=dict(x=0.8, y=0.95, t=0.1, to=[0.48, 0.66], move_t=0.4, move_dur=1.0),
                             arrows=[dict(points=[[0.8, 0.95], [0.48, 0.66]], t=0.4, dur=1.0, dashed=True)])], 3.0),
    S('purple', V(("Dos: con el primer toque, al espacio libre.", 2, 10), ("¡Lejos del rival!", 10, 35, 'whistle')),
      [T('AL ESPACIO', 130, 'white'), dict(PIT, goal=False, zone=dict(x=0.75, y=0.35, r=0.13, t=0.2),
                                          players=[dict(x=0.45, y=0.6, team='a', t=0.1, to=[0.72, 0.38], move_t=1.0, move_dur=0.8), dict(x=0.35, y=0.5, team='b', t=0.1)],
                                          ball=dict(x=0.48, y=0.62, t=0.1, to=[0.74, 0.36], move_t=0.8, move_dur=0.6),
                                          arrows=[dict(points=[[0.48, 0.62], [0.74, 0.36]], t=0.8, dur=0.6)])], 3.0),
    S('orange', V(("Tres: abre el cuerpo...", 2, 10), ("y recibe con el pie más alejado del rival.", 4, 20, 'pop')),
      [T('ABRE EL CUERPO'), dict(type='boot', x=540, y=860, scale=0.9, zone='interior', t=0.1)]),
    CTA()])

for name, v in V_.items():
    for var, hk in (('', v['hook']), ('-tt', v['tt'])):
        d = os.path.join(OUT, name + var); os.makedirs(d, exist_ok=True)
        json.dump({"music": "a", "music_vol": 0.2, "scenes": [hk] + v['scenes']}, open(os.path.join(d, 'spec.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V_))
