---
name: futbol-curiosidades-video
description: Crea los vídeos verticales de curiosidades de fútbol de Alberto con la mascota balón (voz IA, música y animación) a partir de un tema, más el texto del post con hashtags. Úsala cuando pida un vídeo, una tanda de vídeos o el post de la cuenta de curiosidades de fútbol.
---

# Vídeos de curiosidades de fútbol — Tikitaka (@tikitakadatos)

Cuenta: **@tikitakadatos** en Instagram y TikTok. La mascota balón se llama **Tikitaka**.
Publicación automática vía Metricool (marca blogId `8852471`, zona Europe/Madrid) y vídeos alojados
en el repo público GitHub `diaz2806/tikitaka-media` (carpeta `videos/`).

Formato: Reel/TikTok vertical 1080x1920, 30 fps, 30–45 s. Fondo de rayos que gira, títulos gruesos
con contorno negro y sombra roja, subtítulos en cajas oscuras, la mascota balón que hace "pop",
voz de muñeco animada (Edge TTS), música de marimba de fondo y sonidos de pop en cada elemento.
Referencia completa: `examples/por-que-11/` (spec.json + imágenes).

## Requisitos
- Voz: **Microsoft Edge TTS** (gratis), `es-ES-AlvaroNeural` con +22 % de velocidad y +70 Hz de tono (la voz "C"
  elegida por Alberto: aguda, rápida, de muñeco). `edge-tts` se instala solo. Si falla con 403, dile al usuario que
  en claude.ai > Ajustes > Capacidades > "Sitios web permitidos" > Gestionar añada `speech.platform.bing.com`.
  NO uses Piper ni subas el tono con ffmpeg: suena robótico (Alberto lo descartó).
- También hacen falta ffmpeg, numpy, opencv-python y Pillow.

## Cómo escribir la voz (lo que la hace sonar animada)
El motor da a cada frase su propia entonación según la puntuación, así que **la puntuación es la interpretación**:
- `¡...!` sube el tono y acelera: para datos sorprendentes.  `¿...?` sube: para preguntas.
- `...` al final baja y frena: para el suspense ("Al principio...").
- `¡¿Veinte?!` (corto, con ¡¿ ?!) sube mucho: sorpresa exagerada.
- Si la frase empieza por "Sí, sí", "Pues", "Eso sí" u "Ojo", suena a remate o broma.
Estilo: frases cortas (máx. 12–14 palabras), muletillas de personaje ("¿Tú sabías esto?", "¡Venga ya!", "Sí, sí… lo que oyes",
"Ojo, que…"). NUNCA empieces con "¡Eh, eh, eh!" (a Alberto no le gusta): el vídeo arranca directo con la pregunta, repetir el número sorprendente como exclamación, y hablar al espectador de tú. Un vídeo
= 8–14 trozos de voz. Cierre: "¿Lo sabías? ¡Soy Tikitaka! Síguenos para más curiosidades."
Para controlarlo a mano, `voice` puede ser una lista:
`[{"t": "¿Por qué son once?", "rate": 6, "pitch": 25, "fx": "pop"}, {"t": "¡¿Veinte?!", "pitch": 60, "fx": "boing"}]`
(`rate` en % y `pitch` en Hz, sumados a la base; `fx`: `pop` antes, `whistle` o `boing` después). Usa `boing` y
`whistle` 1–2 veces por vídeo como mucho, en el dato estrella.

## Crecimiento (reglas desde la semana 2)
1. **Gancho en el fotograma 0** (lo más importante): la primera escena ya NO es `autocover`, es `hook`:
   `{"hook": "¡Esto lo inventó un semáforo!", "pose": "shock", "image": "tarjetas.png", "bg": "red", "min_dur": 2.4,
   "sub_y": 1150, "voice": [{"t": "¡Las tarjetas rojas las inventó...", "rate": 10, "pitch": 35},
   {"t": "un semáforo!", "rate": 12, "pitch": 50, "fx": "boing"}]}`.
   El texto del gancho es el dato MÁS sorprendente del vídeo dicho como exclamación (no la pregunta del título), con
   un objeto o dibujo grande si lo hay. La voz arranca a los 0,05 s. Prohibido empezar con contexto ("En 1966...").
   Opcionales: `image_x/image_y/image_h`, `mascot_h`, `text_y`, `size`.
2. **Actualidad**: 2–3 vídeos por semana enganchados a la jornada de ese fin de semana o a la noticia de fútbol
   del momento (búscalo en la web al preparar la tanda: partidos grandes de LaLiga/Champions, fichajes). El dato
   sigue siendo curioso y contrastado, pero se publica el día antes o el día del partido.
3. **Series por partes**: al menos una serie de 2–3 partes por semana ("El penalti más raro, parte 1"), la parte 2
   al día siguiente a la misma hora. El cierre de la parte 1 dice "Mañana, la parte 2".
4. **Primer comentario**: rellena `firstCommentText` en Metricool con una pregunta corta para que la gente
   conteste ("¿Tú qué habrías hecho? 👇"). Alberto lo fija a mano si quiere.
5. **Trial Reels**: 1–2 vídeos por semana con `instagramData.type: "TRIAL_REEL"` (se enseñan primero a no
   seguidores). Si Metricool lo rechaza para esta cuenta, vuelve a `REEL` y anótalo en IDEAS.md.
6. Lo que NO hacen los agentes (es de Alberto): comentar en cuentas grandes como Tikitaka y responder comentarios
   en la primera hora.

## Estilo viral (aprendido de cuentas grandes como @resultaaquee)
- **Subtítulos palabra a palabra**: automáticos (grandes y centrados, sincronizados con la voz). Posición con
  `sub_y` en la escena (por defecto 1290); deja ese hueco libre. Se quitan con `"subtitles": false`.
- **Poco texto en pantalla**: en los vídeos nuevos NO uses elementos `caption`; la voz y los subtítulos cuentan la
  historia. En pantalla solo un título corto, chapas, píldoras con la palabra clave y dibujos grandes.
- **Cuenta una historia, no una lista**: "Resulta que en 1970...", situación rara al principio, giro, remate.
  Tikitaka actúa (sorprendido, pensando, corriendo), no solo señala.
- Zoom lento de cámara en todas las escenas (automático).

## Series
- **Curiosidades** (la base): un dato histórico o de reglamento contado como historia.
- **"Tikitaka te enseña"** (2 por semana): técnica (faltas con rosca, penaltis, pase exterior, control orientado,
  chutar más fuerte, vaselina...). La técnica se contrasta como los datos (fuentes de entrenadores) y NUNCA se
  promete lo imposible ("marcarás todas"): usa "tus faltas cambiarán", "el secreto que nadie te explica".
  Cierre: "Guárdalo y pruébalo en tu próximo partido". Diagramas dibujados con Pillow (balón con punto de golpeo,
  vista desde arriba) + elemento `path` para trayectorias. Ejemplo completo: `examples/faltas-con-rosca/`.

## Laboratorio (manda sobre todo lo demás)
Lee `LAB.md` en la raíz de `tikitaka-media` antes de cada tanda: reglas de tema, duración, ritmo y el reparto de
formatos a probar. Cada domingo rellena su tabla con los datos de Metricool (getAnalyticsDataByMetrics: TKPO07,
TKPO13, TKPO15, IGRE23, IGRE24, IGRE30, IGRE12, IGRE21).

## Ideas de Alberto
Antes de elegir temas, lee `IDEAS.md` en la raíz del repo `tikitaka-media` (o pídeselo al usuario si no
lo tienes): ahí apunta Alberto lo que quiere hacer y va primero. Marca con [x] lo que hagas.

## Flujo para cada vídeo
1. **Datos**: busca el tema en la web (fuentes oficiales primero: IFAB/FIFA o hemerotecas) y
   contrasta cada cifra o fecha con al menos 2 fuentes. Lo que sea teoría se dice como teoría
   ("nadie lo sabe al 100%"). La bio de la cuenta promete "datos contrastados": nunca inventes nada.
2. **Guion**: 6–8 escenas. Gancho con la pregunta (portada), contexto, giro o dato sorprendente,
   cierre con la voz "¡Soy Tikitaka! Síguenos para más curiosidades". Cada escena lleva una frase de voz de
   2 a 6 s. En la voz, escribe los números con letras ("mil ochocientos noventa y siete",
   "once") para que la voz no los lea mal; en pantalla van en cifras.
3. **Portada automática (por defecto)**: la primera escena es
   `{"autocover": "¿Pregunta?", "badge": "11", "pose": "point", "min_dur": 2.6, "voice": "..."}`
   (pregunta enorme, Tikitaka señalando, chapa opcional, "¿LO SABÍAS?" y @tikitakadatos). No
   hace falta Gemini. Solo si el usuario quiere una portada especial, dale el prompt de Gemini
   y usa `{"cover": "cover.jpg"}`. Las ilustraciones sencillas se dibujan con Pillow, como
   `cricket.png` y `marcador.png` del ejemplo.
4. **Spec**: crea una carpeta de trabajo por vídeo con `spec.json` y sus imágenes (copia el
   ejemplo y adáptalo).
5. **Revisar sin renderizar**: `python3 scripts/make_video.py spec.json out.mp4 --stills`, junta
   los fotogramas de `stills/` en una cuadrícula y míralos (textos que se salen, solapes).
6. **Render**: `python3 scripts/make_video.py spec.json "Titulo del video.mp4"` (unos 45 s por
   vídeo). Comprueba 1–2 fotogramas con ffmpeg `-ss`. Envía el mp4 con el texto del post.
   Después pasa **siempre** la revisión: `python3 scripts/revisar.py "Titulo del video.mp4"`. Comprueba formato, duración,
   volumen (-14 LUFS) y picos, y guarda una hoja de fotogramas con las zonas que tapan TikTok e Instagram en rojo:
   mírala. Si algo falla o hay texto o una cara bajo el rojo, corrige y vuelve a renderizar antes de publicar.
7. **Tandas**: si pide varios vídeos, investiga todos, escribe todos los specs y renderízalos
   seguidos, para gastar menos mensajes.
8. **Publicar** (si el usuario lo pide, o si es una tanda para programar):
   - Clona `diaz2806/tikitaka-media` (pide acceso con add_repo, access push), copia el mp4 a
     `videos/AAAA-MM-DD-slug.mp4`, haz commit y push a main. URL pública:
     `https://raw.githubusercontent.com/diaz2806/tikitaka-media/main/videos/<archivo>`.
   - Metricool `createScheduledPost` con blogId `8852471`, un post por vídeo, tres al día, a las
     14:00, 18:00 y 19:30 (Europe/Madrid; las 14:00 siempre con el formato que mejor funcione en LAB.md, ahora "Te enseña"), en las redes instagram + tiktok. Campos que funcionan:
     `media: [url]`, `videoCoverMilliseconds: 600`, `text` (el texto del post),
     `instagramData: {type: "REEL", showReelOnFeed: true, isAiGenerated: true}`,
     `tiktokData: {title: "<título corto>", privacyOption: "PUBLIC_TO_EVERYONE", isAigc: true, autoAddMusic: false}`.
     El `title` de TikTok es OBLIGATORIO. Antes de elegir fechas, mira `getScheduledPosts` para
     no repetir día.
   - Comprueba el estado con `getScheduledPosts` y pásale al usuario el `plannerUrl`.

## Formato de spec.json
```json
{"music": "a", "music_vol": 0.11,
 "scenes": [
   {"autocover": "¿Pregunta gancho?", "badge": "11", "min_dur": 2.6, "voice": "¿Pregunta gancho?"},
   {"bg": "blue", "min_dur": 5.0, "voice": "Frase que dice la voz.",
    "elements": [ {"type": "title", ...}, {"type": "mascot", ...} ]}
 ]}
```
- `music`: "a" (marimba alegre, la elegida), "b" (ukelele) o "none". `music_vol`: 0.2 por defecto (se baja sola
  cuando habla Tikitaka y sube en los huecos). Nunca sin música: Alberto quiere fondo siempre.
- La duración de cada escena es `max(min_dur, duración de la voz + 0.8 s)`.
- `bg`: green | blue | orange | purple | red. Alterna los colores entre escenas.
- Todos los elementos aceptan `t` (segundo de la escena en que aparecen con pop), `x` e `y`
  (centro en px; ancho 1080, alto 1920) y `wobble` (grados de balanceo).

| type | campos | notas |
|---|---|---|
| title | text, size (90–160), color, color2 (alterna por líneas), maxw | MAYÚSCULAS, se parte solo en líneas. Arriba: y≈220–330 |
| badge | text, size | chapa amarilla redonda para años o cifras ("1897", "11") |
| caption | text, size (62) | se pone en mayúsculas; caja oscura, y≈1030–1220 |
| pill | text, size, bg (red/yellow), fg | etiqueta tipo "¿LO SABÍAS?" o un dato extra |
| image | path, h, cutout (true quita el fondo blanco) | ilustraciones de Gemini o PNG propios |
| icons | count, cols, colors, stagger, spacing | muñequitos de jugadores que van apareciendo |
| mascot | pose, x, y (base de los pies, ≈1800–1880), h (380–760), flip, enter ("run") | poses: wave, point, think, shock, run |
| path | points [[x,y]×2–4] (curva Bézier), t, dur, color, width, ball (true), dashed | trayectoria que se dibuja con un balón en la punta |

Reglas de maquetación: el título arriba, la mascota abajo (el tercio inferior es suyo) y el
caption entre los dos. Que no se solapen: deja 30 px o más entre las cajas. Un mensaje por escena.

**Zona segura (automática):** el motor recoloca cada escena para que títulos, subtítulos y la cara de Tikitaka no queden
bajo los botones de la app (13 % de arriba, 22 % de abajo, 17 % de la derecha). Baja los títulos y lo que cuelga de ellos,
sube la mascota (solo las piernas pueden quedar tapadas) y la encoge si no cabe. Por eso `y` es orientativo. Para
colocar una escena a mano: `"safe": false` en la escena.

## Estilo y límites
- Mascota: Tikitaka, siempre el balón con cara y zapatillas rojas (`assets/mascot/`). Si hacen falta poses
  nuevas, el usuario se las pide a Gemini con la imagen de referencia, y se recortan con `cutout`.
- Copyright: nada de imágenes de partidos, escudos de clubes, logos de competiciones ni fotos de
  jugadores. Todo ilustrado. Sí se pueden usar banderas y nombres.
- Tono: cercano, de España, con exclamaciones, sin tecnicismos. Primera frase = pregunta.

## Prompts para Gemini
Pide siempre subir la imagen de la mascota y hacerlo en el mismo chat de Gemini.
**Portada**:
```
Vertical 9:16 social media cover. Dark green background with radial light rays from the center and a subtle soccer pitch texture. At the top, huge bold 3D cartoon text in Spanish: "<TÍTULO>" in white and yellow with thick black outline. In the center, a simple illustration of <ELEMENTO>. Bottom left, this mascot character pointing at the illustration. Small red rounded label: "¿LO SABÍAS?". Bold, high contrast, YouTube Shorts thumbnail style.
```
**Ilustración suelta** (para `image` con `cutout: true`):
```
Simple cartoon illustration of <OBJETO>, bold thick black outlines, flat vibrant colors, sticker style, pure white background, no text.
```
Revisa la portada antes de usarla: Gemini se equivoca con números y letras (p. ej. dorsales repetidos).

## Texto del post (IG + TikTok) — obligatorio en cada vídeo
Cada vídeo lleva su descripción y sus hashtags en `posts.json` (o en la respuesta). Nunca uses un texto genérico.

**Descripción** (3–5 líneas cortas, de 150 a 300 caracteres):
1. **Gancho curioso** en la primera línea, que es lo único que se ve sin pulsar "más": un dato sorprendente o una
   pregunta que pique, NO el título del vídeo repetido. Ejemplo: "En 1870 había partidos de 20 contra 20 😳".
2. **Un dato extra que NO sale en el vídeo**, para premiar al que lee (y contrastado igual que el resto).
3. **Pregunta para comentar**, concreta y fácil de contestar: "¿Con cuántos jugadores crees que se suspende un
   partido? 👇". Los comentarios empujan el vídeo más que los likes.
4. Palabras clave en lenguaje natural, como las buscaría la gente ("por qué se juega con 11 jugadores", "historia del
   fútbol"). TikTok e Instagram usan el texto como buscador, así que no puede ser solo emojis.
5. Firma: "Soy Tikitaka ⚽ y cada día te cuento una".

**Hashtags** (6–8; en TikTok van en el texto, en Instagram al final):
- 2 del nicho (siempre): `#futbol` `#curiosidadesdelfutbol`
- 2–3 del tema concreto, que es lo que la gente busca: el reglamento, el objeto, el torneo, el país o el equipo del dato
  (`#reglasdelfutbol` `#mundial` `#balondeoro` `#laliga`…). Si sale un club o una selección, su hashtag (solo el
  nombre, sin usar su escudo en el vídeo).
- 1–2 de actualidad o virales (pueden ser de público amplio si el vídeo los menciona aunque sea de pasada): antes de cada tanda, busca en la web qué está sonando esa semana en el fútbol español
  (partido grande, fichaje, torneo) y, si el vídeo tiene relación real, añade ese hashtag. Si no la tiene, no lo metas:
  un hashtag sin relación hace que el vídeo llegue a gente a la que no le interesa y lo hunde.
- 1 de formato: `#sabiasque` o `#datoscuriosos`. En TikTok añade `#fyp` o `#parati`; en Instagram, `#reels`.
- No repitas exactamente el mismo bloque en todos los vídeos: varía los del tema y los de actualidad.

Plantilla:
```
<Gancho curioso> 😳
<Dato extra que no sale en el vídeo>
<Pregunta concreta> 👇
Soy Tikitaka ⚽ y cada día te cuento una
#futbol #curiosidadesdelfutbol #<tema1> #<tema2> #<actualidad> #sabiasque #fyp
```
En `posts.json` guarda `text` (descripción + hashtags) y `tiktokTitle` (título corto de 3–6 palabras con un emoji).
Nota honesta: los hashtags ayudan a que la plataforma clasifique el vídeo; lo que de verdad lo mete en el "Para ti"
es que la gente lo vea entero y comente. El gancho de los primeros 2 segundos es lo que más manda.

## Temas pendientes (ideas, sin verificar)
Balón blanco y negro · El campo no mide siempre lo mismo · Portería de 7,32 m · Origen del fuera
de juego · Cambio de campo en el descanso · Si revienta el balón · Portero que marca de saque de
puerta · Por qué el portero viste distinto · Tarjetas y el semáforo · Gol directo de saque de banda ·
Balón de 32 paneles · Mínimo de jugadores · Desde cuándo hay dorsales · El penalti lo inventó un
portero · Franjas del césped · Spray del árbitro · Km que corre un jugador · Por qué 90 minutos ·
Tiempo añadido · Autogol de saque de banda.
Hechos: "¿Por qué son 11 jugadores?" (ejemplo; programado el 14-12-2026).

## Automatización
`make_video.py` es un CLI sin interacción (spec.json → mp4). Un agente o un pipeline puede
generar specs, llamarlo en bucle, hacer push al repo de media y programar con Metricool, sin
ningún paso manual (la portada es automática).

## Reglas v2 (21 dic) — aplicar en todas las tandas
- **Duración 18-22 s.** Gancho + 3 consejos/datos + cierre. Escenas de unos 2,5 s (`min_dur` 2.4-3).
- **"Te enseña" siempre con diagrama animado**, nunca solo texto + mascota:
  - `pitch`: campo desde arriba. `{type:'pitch', x, y, w, h, goal:true|false, players:[{x,y (0-1), team:'a'|'b'|'gk', label, t, to:[x,y], move_t, move_dur}], ball:{x,y,to,move_t,move_dur}, arrows:[{points:[[x,y]..] (0-1), t, dur, dashed}], zone:{x,y,r,t}}`.
  - `boot`: bota vista desde arriba con zona que brilla. `{type:'boot', x, y, scale, zone:'interior'|'empeine'|'punta'|'exterior', rot}`. El pie izquierdo de una pareja usa `exterior` para su interior.
  - `head`: cabeza de perfil con la frente marcada. `{type:'head', x, y, scale}`.
  - Los subtítulos bajan solos bajo estos diagramas; no pongas `pill` debajo de ellos (va arriba, y≈370).
- **Series encadenadas:** el cierre de cada "Te enseña" anuncia el siguiente ("PRÓXIMO: …") y el texto del post también.
- **TikTok va aparte:** cada vídeo se renderiza dos veces, con el mismo cuerpo y otro gancho. Instagram lleva el gancho afirmativo y TikTok una **pregunta o polémica** ("¿Por qué tu chut no tiene fuerza?"). Se publican **dos posts**: uno solo `instagram` (con `instagramData`) y otro solo `tiktok` (con `tiktokData` y **sin** `instagramData`, si no Metricool da error). Vídeos `…-tt.mp4`.
- **Comentarios:** Alberto responde en la primera hora. Si alguien pregunta algo bueno, apúntalo en IDEAS.md como vídeo-respuesta.

## Publicación por Buffer (desde el 23-12-2026) — sustituye al paso de Metricool
Metricool gratis solo publica 20 al mes (cuenta una por red), así que **ya no se programa en Metricool**: solo se usa para leer estadísticas.
- Buffer, organización "My organization" `6b2bcdae2e2b56f64615ff19`. Canales: Instagram `6b2c444b01be4a856cd07db7` (business) y TikTok `6b2c449901be4a856cd08dd4`.
- Plan gratis: **máximo 10 publicaciones programadas por canal a la vez**. Con 3 vídeos al día la cola dura unos 3 días, así que hay que rellenarla dos veces por semana (miércoles y sábado).
- Flujo: `upload_asset` con la URL raw del mp4 en GitHub → `create_post` con `schedulingType: automatic`, `mode: customScheduled`, `dueAt` en hora de Madrid y `assets: [{video:{id, metadata:{thumbnailOffset:600}}}]`.
  - Instagram: `metadata.instagram = {type:'reel', shouldShareToFeed:true, isAiGenerated:true}`.
  - TikTok: `metadata.tiktok = {title, isAiGenerated:true}` y el vídeo `-tt` con su propio gancho.
- El primer comentario es de pago en Buffer: la pregunta o la llamada a etiquetar va **dentro del texto**, antes de los hashtags.

## Tanda 27 dic - 1 ene (25-12-2026)
- 18:00 = truco en 3D (motor `skill/futbolin3d`, trucos nuevos: escuadra, colocado, cruzado, trivela). 14:00 y 19:30 = historias 2D con nombre propio.
- Buffer: 4 por canal programados y el resto en **borrador con su hora**. Para rellenar la cola: pasar los borradores a programados (`edit_post` con `mode: customScheduled`, misma `dueAt`, `saveToDraft: false`) cuando haya hueco (máx. 10 por canal). Todo está en `tandas/2026-12-25-semana/posts.json`.

## Tanda 2–5 ene 2027
- 18:00 = truco 3D nuevo cada día (rosca, fuerte, palocorto, centro en `futbolin3d/trucos.js`). 14:00 y 19:30 = historias 2D con nombre propio (Iniesta 116', Alisson, Messi 91, Tom King 96 m, Baggio 94, City 1938, Cristiano 5 Mundiales, Yashin).
- Todo subido a Buffer como BORRADOR con su dueAt; la tarea diaria "Rellenar cola de Buffer Tikitaka" (19:56) los va programando hasta 10 por canal.
- Datos contrastados con 2+ fuentes (FIFA/RFEF/UEFA, Guinness, Sky, ESPN, FC Barcelona, Wikipedia).

## Tanda 6–9 ene 2027 (25-12-2026) — todo en 3D por el listón de calidad
- 14:00 = truco 3D nuevo (CLAUDE.md: el formato ganador va a las 14:00): `paradinha`, `bote`, `zurdo` (la rosca en espejo: `MIR` voltea la imagen, no los subtítulos) y `mediavolea`, en `futbolin3d/trucos.js`/`trucos.json`.
- 18:00 y 19:30 = **historias en el futbolín 3D** (nuevo, sustituye a las historias 2D, que no pasan el listón: fondo plano, más de 5 palabras en pantalla y más de 20 s).
  - Motor: `futbolin3d/historia.js` + `historias.json` (una entrada por historia, una escena por plano). Planos: `mesa`, `marcador`, `muro` (`quieto`), `gol`/`golfrente` (`to:[x,y]`, `alto`), `parada` (`lado`), `copa`, `oro`, `tarjeta`, `cara` (siempre la última, con la pregunta).
  - `txt` = rótulo grande (≤5 palabras, `|` parte la línea); en las escenas con rótulo no salen subtítulos, para no pasar de 5 palabras en pantalla. La escena 0 lleva siempre rótulo (se entiende sin sonido).
  - `python3 voz_historia.py CLAVE`, `python3 render.py prueba h_CLAVE` (hoja) y `python3 render.py video.mp4 h_CLAVE`. Apunta a 15–20 s (unas 12–14 s de voz en 6–7 escenas).
- Las historias 2D de esta tanda se renderizaron primero y se rehicieron en 3D; `tandas/2027-01-06-semana/build.py` queda solo como guion.
- edge-tts en la nube: si falla con "certificate verify failed", añade `/root/.ccr/ca-bundle.crt` al `cacert.pem` de certifi (lo usa edge-tts).

## Trucos 3D en Blender (desde 26 dic 2026) — sustituye a futbolin3d para los trucos
`skill/blender3d/`: estadio nocturno con focos, gradas con público, vallas LED "TIKITAKA DATOS", césped con briznas, red que se deforma, bota y cara de Tikitaka. Misma coreografía y frases que `futbolin3d/trucos.json`.
1. Voz: en `futbolin3d/`, `EDGE_CA=~/.ccr/ca-bundle.crt python3 voz_trucos.py TRUCO`; copia `voz.json` y `v0..v6.wav` a una carpeta del truco (DIR).
2. Prueba: `python3 blender3d/truco.py TRUCO prueba DIR/voz.json DIR/p 40` (14 fotogramas sueltos; míralos con el listón de CLAUDE.md).
3. Render: `SPP=12 python3 blender3d/truco.py TRUCO video DIR/voz.json DIR/v 40` (~12 s por fotograma en 2 núcleos: ~80 min por vídeo de 14 s).
4. Montaje: `python3 blender3d/compose.py TRUCO DIR salida.mp4` (escala a 1080x1920, brillo de focos, viñeta, subtítulos Archivo, audio del motor web).
Trucos soportados: rosca, fuerte, palocorto, centro (los "GEN"). Para uno nuevo: trayectoria en PATH, guía en GUIA y entrada en GEN/BU/hitDir.
Necesita `pip install bpy` (Blender 5.3 como módulo de Python).

## Formato "curiosidad + truco" (29-12-2026) — el ganador, va a las 14:00 y 18:00
Datos: el gol olímpico 3D (27 dic) hizo 15.370 visitas en IG (11.548 de alcance, 45 guardados, 11,5 s de media). Arranca con
una curiosidad o mito ("Desde el córner no se puede marcar… ¿seguro?") y acaba en el truco. Las historias puras se quedan en ~120.
Alberto: "la clave es cosas que pueda cambiar la gente para mejorar en el juego junto a curiosidades".
- Estructura (7 escenas del futbolín 3D): 0 = curiosidad con nombre propio como gancho; 1–5 = el truco (qué no hacer, punto de
  golpeo, golpeo, vuelo, gol); 6 = se cierra el bucle con el dato (fecha, partido) y una pregunta.
- Motor: `futbolin3d/trucos.js` tiene alias `AL` (nombre → [coreografía, espejo]): `beckham` (vaselina), `ronaldinho` (rasa,
  espejo), `zidane` (media volea zurda), `cristiano` (sin rosca), `rcarlos` (trivela zurda), `baggio` (colocado), `ghiggia`
  (cruzado, espejo), `ceni` (rosca con barrera). Para uno nuevo: frases en `trucos.json` y entrada en `AL` (y en `AL` de
  `audio_trucos.py`). Gol olímpico con otra voz: `voz_olimpico_origen.py` (olimpico.js lee `txt` de voz.json).
- Render: ~8 min por vídeo (no hace falta Blender). Tanda: `tandas/2027-01-01-curiosidad-truco/posts.json` (sustituye a las
  historias de las 14:00 y 18:00 del 1 al 9 ene; las 19:30 siguen siendo historia 3D para comparar).

## TikTok (29-12-2026)
- Máximo 2 al día en TikTok (14:00 y 18:00, solo trucos). Las historias van solo a Instagram: en TikTok se dejan en borrador con la etiqueta "TikTok pausa" (tag 6b3402ca83506ddadddff0a6) y una fecha lejana, para que la tarea diaria no las programe.
- Orden diario desde el 30 dic: 14:00 curiosidad + truco (nuevo), 18:00 truco 3D anterior, 19:30 historia (solo IG).
