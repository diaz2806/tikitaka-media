import json, shutil, os
OJO = {"bg": "red", "min_dur": 5.0, "sub_y": 1290,
  "voice": [{"t": "Ojo, que es una función nueva, todavía en pruebas...", "rate": 0, "pitch": 5},
            {"t": "y necesitas Claude de pago: Pro o superior.", "rate": 4, "pitch": 15},
            {"t": "¡Vale para iPhone y para Android!", "rate": 8, "pitch": 30}],
  "elements": [{"type": "title", "text": "¡OJO!", "size": 160, "color": "yellow", "y": 260, "t": 0, "wobble": 2},
               {"type": "pill", "text": "SOLO CON CLAUDE PRO O SUPERIOR", "size": 50, "bg": "yellow", "y": 520, "t": 0.5},
               {"type": "title", "text": "IPHONE Y ANDROID", "size": 80, "color": "white", "y": 720, "t": 3.2},
               {"type": "mascot", "pose": "think", "x": 540, "y": 1880, "h": 520, "t": 0.4}]}
def phone_scene(voice):
    return {"bg": "green", "min_dur": 5.5, "sub_y": 1345, "sub_size": 104, "voice": voice,
      "elements": [{"type": "image", "path": "phone_vacio.png", "h": 1060, "x": 540, "y": 700, "t": 0},
                   {"type": "image", "path": "widget_slot.png", "x": 540, "y": 385, "t": 0.7},
                   {"type": "mascot", "pose": "shock", "x": 900, "y": 1890, "h": 380, "t": 0.9}]}
def chat_scene(voice, title="SOLO SE LO PIDES"):
    return {"bg": "purple", "min_dur": 5.0, "voice": voice,
      "elements": [{"type": "title", "text": title, "size": 100, "color": "yellow", "y": 230, "t": 0},
                   {"type": "image", "path": "chat.png", "x": 540, "y": 640, "t": 0.4},
                   {"type": "mascot", "pose": "point", "x": 830, "y": 1880, "h": 440, "t": 0.6}]}
def big_scene(title, voice):
    return {"bg": "orange", "min_dur": 5.0, "voice": voice,
      "elements": [{"type": "title", "text": title, "size": 96, "color": "white", "y": 240, "t": 0},
                   {"type": "image", "path": "widget_big.png", "h": 412, "x": 540, "y": 680, "t": 0.4, "wobble": 1.5},
                   {"type": "mascot", "pose": "wave", "x": 540, "y": 1880, "h": 500, "t": 0.6}]}
def news_scene(voice, pill="NUEVO EN CLAUDE", title="WIDGETS HECHOS CON IA"):
    return {"bg": "blue", "min_dur": 4.5, "voice": voice,
      "elements": [{"type": "title", "text": title, "size": 120, "color": "yellow", "color2": "white", "y": 290, "t": 0},
                   {"type": "pill", "text": pill, "size": 56, "bg": "red", "y": 620, "t": 0.5},
                   {"type": "mascot", "pose": "shock", "x": 540, "y": 1880, "h": 560, "t": 0.4}]}
def close(voice, comment):
    return {"bg": "green", "min_dur": 4.5, "voice": voice,
      "elements": [{"type": "title", "text": "¿LO SABÍAS?", "size": 150, "color": "yellow", "y": 290, "t": 0},
                   {"type": "pill", "text": "EL PROMPT, EN LA DESCRIPCIÓN", "size": 52, "bg": "red", "y": 540, "t": 0.4},
                   {"type": "title", "text": comment, "size": 72, "color": "white", "y": 740, "t": 1.0},
                   {"type": "mascot", "pose": "run", "x": 540, "y": 1800, "h": 600, "t": 0, "enter": "run"}]}

V = {}
V["rm"] = {"title": "El Madrid en tu móvil", "music": "a", "music_vol": 0.2, "scenes": [
  {"autocover": "¿El Madrid en tu móvil?", "badge": "IA", "pose": "point", "min_dur": 2.8,
   "voice": [{"t": "¿Quieres al Madrid en la pantalla de tu móvil... sin abrir ninguna app?", "rate": 6, "pitch": 25, "fx": "pop"}]},
  news_scene([{"t": "¡Pues desde esta semana se puede!", "rate": 8, "pitch": 35},
              {"t": "Claude, la inteligencia artificial, ya te fabrica widgets para el móvil.", "rate": 4, "pitch": 15}]),
  chat_scene([{"t": "Solo le escribes lo que quieres.", "rate": 2, "pitch": 10},
              {"t": "Por ejemplo... una cuenta atrás para el próximo partido del Madrid.", "rate": 4, "pitch": 20}]),
  phone_scene([{"t": "¡Y listo!", "rate": 10, "pitch": 45, "fx": "pop"},
               {"t": "Real Ávila contra Real Madrid, en Copa.", "rate": 4, "pitch": 15},
               {"t": "¡Mañana a las nueve de la noche!", "rate": 8, "pitch": 40, "fx": "boing"}]),
  big_scene("SIN ABRIR NINGUNA APP", [{"t": "Lo pones en la pantalla de inicio...", "rate": 0, "pitch": 5},
              {"t": "y cada vez que miras el móvil, ¡sabes cuánto falta!", "rate": 8, "pitch": 30}]),
  OJO,
  close([{"t": "¿Lo sabías? Te dejo el prompt en la descripción.", "rate": 6, "pitch": 25},
         {"t": "¡Soy Tikitaka! Síguenos para más curiosidades.", "rate": 8, "pitch": 25, "fx": "pop"}], "COMENTA DE QUÉ EQUIPO ERES")]}
V["fcb"] = {"title": "El Barça en tu móvil", "music": "a", "music_vol": 0.2, "scenes": [
  {"autocover": "¿El Barça en tu móvil?", "badge": "1º", "pose": "point", "min_dur": 2.6,
   "voice": [{"t": "¿Eres del Barça? ¡Esto te va a encantar!", "rate": 6, "pitch": 30, "fx": "pop"}]},
  news_scene([{"t": "Claude, la inteligencia artificial, ahora te crea widgets para el móvil.", "rate": 4, "pitch": 15},
              {"t": "Sí, sí... lo que oyes.", "rate": 0, "pitch": 20}]),
  chat_scene([{"t": "Le pides uno con la posición del Barça en la liga...", "rate": 2, "pitch": 10},
              {"t": "los puntos, ¡y el próximo partido!", "rate": 6, "pitch": 30}], "SOLO SE LO PIDES"),
  phone_scene([{"t": "¡Y aquí está!", "rate": 10, "pitch": 45, "fx": "pop"},
               {"t": "Primero, con cuarenta y ocho puntos...", "rate": 2, "pitch": 10},
               {"t": "¡ocho más que el Madrid!", "rate": 8, "pitch": 45, "fx": "boing"}]),
  big_scene("TODO DE UN VISTAZO", [{"t": "Y debajo, lo que viene:", "rate": 0, "pitch": 5},
              {"t": "¡Barça contra Real Sociedad, este sábado a las nueve de la noche!", "rate": 6, "pitch": 30}]),
  OJO,
  close([{"t": "¿Quieres el de tu equipo? ¡Comenta cuál!", "rate": 6, "pitch": 30},
         {"t": "¡Soy Tikitaka! Síguenos para más curiosidades.", "rate": 8, "pitch": 25, "fx": "pop"}], "¿CUÁL ES TU EQUIPO?")]}
V["porra"] = {"title": "La porra en tu móvil", "music": "a", "music_vol": 0.2, "scenes": [
  {"autocover": "¿Haces porra con tus amigos?", "badge": "J17", "pose": "point", "min_dur": 2.6,
   "voice": [{"t": "¿Haces porra con tus amigos? ¡Mira esto!", "rate": 6, "pitch": 30, "fx": "pop"}]},
  news_scene([{"t": "Se acabó sumar los puntos a mano en el grupo...", "rate": 0, "pitch": 5},
              {"t": "¡ahora lo hace un widget!", "rate": 8, "pitch": 40}], pill="CON CLAUDE, LA IA", title="ADIÓS A LAS CUENTAS"),
  chat_scene([{"t": "Con Claude, la inteligencia artificial,", "rate": 2, "pitch": 10},
              {"t": "le pides uno con la clasificación de vuestra porra.", "rate": 4, "pitch": 20}]),
  phone_scene([{"t": "¡Y aquí lo tienes!", "rate": 10, "pitch": 45, "fx": "pop"},
               {"t": "Quién va primero, quién va último...", "rate": 4, "pitch": 15},
               {"t": "¡y tu pronóstico para el Barça - Real Sociedad de mañana!", "rate": 8, "pitch": 35, "fx": "boing"}]),
  big_scene("SIEMPRE AL DÍA", [{"t": "Apuntáis los resultados en una hoja de cálculo, la conectas...", "rate": 4, "pitch": 5},
              {"t": "¡y el widget te enseña quién manda!", "rate": 8, "pitch": 30}]),
  OJO,
  close([{"t": "¿Quién va primero en tu porra? ¡Comenta!", "rate": 6, "pitch": 30},
         {"t": "¡Soy Tikitaka! Síguenos para más curiosidades.", "rate": 8, "pitch": 25, "fx": "pop"}], "¿QUIÉN GANA TU PORRA?")]}
for k, spec in V.items():
    json.dump(spec, open(f"{k}/spec.json", "w"), ensure_ascii=False, indent=1)
