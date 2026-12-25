# Futbolín 3D (prueba)

Escenas en 3D con three.js para los "Tikitaka te enseña": campo de futbolín, muñecos, portería con red, bota, balón y
Tikitaka con cara. Primer vídeo: `videos/2026-12-22-1800-te-ensena-faltas-3d.mp4`.

- `voz.py`: las frases. `escena.js`: mundo, cámaras (`pose`) y subtítulos (`TXT`, una frase por escena, igual que en `voz.py`).
- `audio.py`: voz, efectos y música. `render.py`: hoja de prueba y vídeo final (instrucciones dentro).
- Para otro truco: reutiliza `player`, `mkBoot`, balón, portería y red, y escribe un `pose` nuevo.
- Segundo truco, gol olímpico: `olimpico.js`, `voz_olimpico.py`, `audio_olimpico.py`. Se saca con `python3 voz_olimpico.py` y
  `python3 render.py prueba olimpico` (o `render.py video.mp4 olimpico`).
- Más trucos en un solo archivo: `trucos.js` (escenas) y `trucos.json` (frases): `panenka`, `sinrosca`, `rasa`, `vaselina`.
  `python3 voz_trucos.py panenka`, luego `python3 render.py prueba panenka` y `python3 render.py video.mp4 panenka`.
  Para añadir uno: sus frases en `trucos.json` y, en `trucos.js`, su trayectoria, su punto de golpeo y su bloque en `pose`.

Es un experimento: compáralo con los "Te enseña" normales (abandono en 3 s, % visto, guardados) antes de hacerlo plantilla.

- **Historias** (sin truco, para las 18:00 y 19:30): `historia.js` + `historias.json`. `python3 voz_historia.py estambul`,
  `python3 render.py prueba h_estambul`, `python3 render.py video.mp4 h_estambul`. Planos y campos: ver `skill/SKILL.md` (tanda 6–9 ene).
