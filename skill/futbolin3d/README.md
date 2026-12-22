# Futbolín 3D (prueba)

Escenas en 3D con three.js para los "Tikitaka te enseña": campo de futbolín, muñecos, portería con red, bota, balón y
Tikitaka con cara. Primer vídeo: `videos/2026-12-22-1800-te-ensena-faltas-3d.mp4`.

- `voz.py`: las frases. `escena.js`: mundo, cámaras (`pose`) y subtítulos (`TXT`, una frase por escena, igual que en `voz.py`).
- `audio.py`: voz, efectos y música. `render.py`: hoja de prueba y vídeo final (instrucciones dentro).
- Para otro truco: reutiliza `player`, `mkBoot`, balón, portería y red, y escribe un `pose` nuevo.
- Segundo truco, gol olímpico: `olimpico.js`, `voz_olimpico.py`, `audio_olimpico.py`. Se saca con `python3 voz_olimpico.py` y
  `python3 render.py prueba olimpico` (o `render.py video.mp4 olimpico`).

Es un experimento: compáralo con los "Te enseña" normales (abandono en 3 s, % visto, guardados) antes de hacerlo plantilla.
