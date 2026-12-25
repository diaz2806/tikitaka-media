# tikitaka-media

Repo de la cuenta @tikitakadatos (curiosidades de fútbol con la mascota Tikitaka).

- `skill/` — motor y guía. **Lee `skill/SKILL.md` antes de hacer cualquier vídeo.**
- `videos/` — mp4 finales (`AAAA-MM-DD-slug.mp4`). Buffer los coge por la URL raw de GitHub (Metricool solo para estadísticas).
- `tandas/AAAA-MM-DD/` — spec.json de cada vídeo + posts.json de la tanda.

Reglas: datos contrastados (2+ fuentes), nada de imágenes de partidos/escudos/fotos de jugadores,
voz con números escritos en letras, tres vídeos al día: 14:00 (siempre el formato ganador, ahora "Te enseña"), 18:00 y 19:30.

## Listón de calidad (obligatorio en TODOS los vídeos, también en las tareas automáticas)
Referencia: reel de @umora.co "Claude + Blender" (25 dic 2026): un solo plano bonito vale más que diez gráficos.
Antes de subir un vídeo, revisa 4 fotogramas a tamaño real (0 s, 1 s, mitad, final). Si alguno falla, se rehace:
1. El segundo 0 ya es bonito y se entiende sin sonido (nada de pantallas vacías o solo texto).
2. Cada plano tiene profundidad: luz con dirección, sombras, fondo desenfocado o con capas. Nada plano/vacío.
3. Máximo 2 colores fuertes por plano + el verde del campo; texto grande y como mucho 5 palabras en pantalla.
4. Movimiento en todo momento (cámara o elementos); ningún plano quieto más de 1,5 s.
5. Un solo mensaje por vídeo y final con giro o pregunta. 15–20 s.
6. Nada de primitivas "de primer prompt" (cilindros pelados, cuadrados): si se nota que es de juguete sin querer, no vale.
