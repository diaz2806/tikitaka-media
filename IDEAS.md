# Ideas de Alberto para próximos vídeos (Tikitaka)

Lista viva. Cuando Alberto propone algo, se apunta aquí. Al preparar una tanda, mira esto ANTES que la lista
de temas de skill/SKILL.md, y marca con [x] lo que ya esté hecho (con la fecha).

## Vídeos especiales
- [x] (programado 21-12-2026) **"¿Por qué hablo así?"**: vídeo sobre la voz de Tikitaka, que recuerda a los Mii de Tomodachi Life.
  Tono de broma ("soy primo lejano de los Mii"). En ESTE vídeo sí van hashtags de Tomodachi Life / Mii porque
  tienen relación real. Sin imágenes, música ni logos de Nintendo: solo se menciona por el nombre.
  (Idea de Alberto, 15-12-2026)

## Rumbo (16-12-2026)
Alberto quiere centrar más la cuenta en **cosas que puedes aprender o hacer**, sin dejar del todo las curiosidades.
Para las tandas: subir "Tikitaka te enseña" a 3 por semana y meter 1 vídeo "duelo físico" (abajo) por semana.
Revisar en Metricool tras 2 semanas qué rinde más y ajustar el reparto.

## Series
- [ ] **Tikitaka te enseña** (ahora 3 por semana): técnica con diagramas. Hecho: faltas con rosca (19-12), penaltis (20-12), chutar más fuerte (22-12), control orientado (25-12).
  Pendientes: penaltis, golpeo "a lo Cristiano" sin efecto, pase con el exterior, control orientado, chutar más
  fuerte, vaselina. Nuevas (sin verificar): saltar más alto para cabecear (impulso con una pierna o con dos),
  proteger el balón con el cuerpo, primer toque con el pecho, cambio de ritmo para irte de tu marca,
  regate de la croqueta, cómo colocarte en una barrera, chutar con la pierna mala.
- [ ] **Duelo físico** (hecho: alto contra bajito, 23-12) (idea nueva, inspirada en un reel de baloncesto de @detrasdelsalto, "Edwards vs Morant:
  tanque contra resorte", que Alberto vio petarlo): dos jugadores con físicos opuestos y el porqué de cómo
  juegan cada uno. Monigotes de palo sencillos sobre fondo liso, una balanza con altura y peso de cada uno,
  flechas de fuerza, una chapa con la diferencia ("+23 KG") y un final con la historia de alguno.
  Tikitaka presenta y comenta; los monigotes se dibujan con Pillow y el elemento `path`.
  Ideas (todo por contrastar): zancada larga contra pasos cortos (velocidad punta frente a regate en corto),
  el delantero "tanque" contra el bajito que gira rápido, cómo un jugador bajo gana balones aéreos
  (salto y momento de despegue), por qué los porteros altos llegan antes a la escuadra.
  Ojo: datos físicos (altura, peso, velocidad) de fuentes oficiales y nada de fotos ni caras reales; solo monigotes y nombres.

## Formato
- Estilo de @resultaaquee: historia con personajes que actúan, subtítulos palabra a palabra, poco texto en pantalla.
- La voz tipo Mii es parte del personaje: no cambiarla. Responder a los comentarios sobre la voz en tono Tikitaka.

## Hashtags
- Alberto prefiere arriesgar con hashtags de público amplio cuando haya alguna relación con el vídeo
  ("traer público es público"). Regla: se pueden añadir 1–2 de temas virales si el vídeo los menciona aunque sea de
  pasada; nunca si no tienen nada que ver.

## Material nuevo de Gemini (pedido el 16-12-2026)
Alberto va subiendo poses a `skill/assets/mascot/`, objetos a `skill/assets/props/` y fondos a `skill/assets/fondos/`
(lista y prompts en el doc "Pedidos a Gemini para Tikitaka"). En la tanda del sábado: limpiar la marca de agua de
Gemini si quedó en una esquina, recortar con `cutout`, usar las poses nuevas y añadir al motor la opción de fondo con
imagen (`bg_image`) para las escenas normales.

## Pedir a Gemini (21-12-2026) — piezas para los diagramas de "Te enseña"
Mismo estilo que Tikitaka: dibujo animado, contorno negro grueso, colores planos y vivos, **fondo blanco liso**,
sin texto, sin marcas ni logos, sin escudos. Una imagen por pieza, cuadrada. Guardar en `skill/assets/props/`
con el nombre indicado. Luego Claude las recorta con `cutout` y las anima (la zona que brilla la pone el motor).

| Archivo | Prompt para Gemini |
|---|---|
| `bota_arriba.png` | "Bota de fútbol genérica vista desde arriba, puntera hacia arriba, cordones blancos, negra con detalles rojos, estilo cartoon con contorno negro grueso, fondo blanco liso, sin logos ni texto." |
| `bota_lado.png` | "Bota de fútbol genérica vista de lado, puntera a la derecha, negra con detalles rojos, estilo cartoon con contorno negro grueso, fondo blanco liso, sin logos ni texto." |
| `pie_golpeando.png` | "Pierna de futbolista con bota golpeando un balón blanco y negro con el empeine, vista de lado, estilo cartoon con contorno negro grueso, fondo blanco liso, sin logos." |
| `cabeza_jugador.png` | "Cabeza de un futbolista joven de perfil mirando a la derecha, expresión concentrada, ojos abiertos, estilo cartoon con contorno negro grueso, fondo blanco liso." |
| `portero.png` | "Portero de fútbol cartoon de frente, brazos abiertos y piernas flexionadas, guantes grandes, camiseta azul celeste lisa sin escudo, contorno negro grueso, fondo blanco liso." |
| `jugador_rival.png` | "Futbolista cartoon de cuerpo entero corriendo, camiseta roja lisa sin escudo ni número, contorno negro grueso, fondo blanco liso." |
| `jugador_amarillo.png` | "Mismo futbolista cartoon, camiseta amarilla lisa sin escudo ni número, corriendo con un balón blanco y negro en los pies, contorno negro grueso, fondo blanco liso." |
| `tikitaka_navidad.png` | "La misma mascota balón [adjuntar la hoja de Tikitaka] con gorro de Papá Noel, saludando, mismo estilo, fondo blanco liso." |

Prioridad: bota_arriba, cabeza_jugador y portero (sustituyen los dibujos actuales del motor). El resto, cuando haya rato.
