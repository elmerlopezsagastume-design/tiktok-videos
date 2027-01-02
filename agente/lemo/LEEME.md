# Kit Lemo-Opuscar para TikTok vertical (1080x1920, 30 fps)
Probado el 2027-01-01. Instalar + voz + música + render de 90 s: unos 5 minutos. La primera mezcla baja 414 MB de instrumentos.

## Pasos
1. `. agente/lemo/preparar.sh` (deja LIB, PY y PATH; repetirlo en cada comando de Bash nuevo, es rápido la segunda vez).
2. Estilo (pedido de Elmer, 2027-01-01 19:51): cada video en un estilo DISTINTO de `agente/lemo/estilos-dinero.md`, nunca 3D. Lee completo `$LIB/styles/<estilo>/STYLE.md` y lo necesario de `$LIB/TECHNIQUE.md`.
3. Copia `ejemplo/` a `proyectos/<nombre>/` y borra sus fotos. Del ejemplo se reutiliza SOLO el motor (carga de film.json, at(), S(), eventos, subtítulos, portada). Fondo, paleta, letras, trazos y escenas se hacen de nuevo según el estilo. No debe parecerse al video de la FIFA. Las fuentes nuevas se bajan con npm (@fontsource/..., licencia OFL) a `fonts/`.
4. `$PY agente/lemo/voz.py proyectos/<nombre>` crea `film.json` e imprime DURACION (debe dar 61 a 95).
5. `sh agente/lemo/cuadros.sh proyectos/<nombre> /tmp/hoja.jpg 0 2 6 10 ...` y revisa la hoja con Read. Corrige antes del render.
6. `sh agente/lemo/producir.sh proyectos/<nombre> videos/<archivo>.mp4`

## Contrato de index.html
`window.DUR`, `window.render(t)` (todo depende solo de t; azar con semilla), `window.EV` (eventos de sonido: cut, paper, ring, hit, tick, pop, rewind, silencio), `window.READY=true`.
Los tiempos salen de `film.json`: `at('l02',1)` = momento en que se dice la parte 1 de la línea l02. `S('l03')` = inicio de escena. Cada id de línea usado en el html debe existir en guion.json.

## Zona segura de TikTok
Contenido importante entre x 70-950 y y 170-1330. Subtítulos en y 1440. Debajo de 1550 y a la derecha de 960 tapan los botones.
Movimiento constante: ninguna imagen quieta más de 3 s (acercamiento, círculo, cifra que sube, corte). La escena llena los 1080x1920 completos, con fondo propio del estilo hasta los bordes.
Portada en t < 0.6: etiqueta, titular enorme y la escena más llamativa de fondo.

## Fotos y película reales
Solo dominio público, CC0 o CC BY (con crédito en pantalla y en el caption). Nada con NC, ND, SA, ni logotipos. Si Wikimedia responde 429, respeta su espera: no insistas; usa dibujo marcado como "ESQUEMA".
Nunca pongas la foto de alguien de modo que parezca acusado de algo que no se le atribuye.

## Tildes
Revisa que Á É Í Ó Ú Ñ y ¿ ¡ existan en la letra elegida, también en mayúsculas ("SÍGUEME", "NÚMERO"). Si la letra no las trae, dibuja la tilde o usa otra letra. En el video de los 100 sobres salieron como minúsculas.

## Pop art (2027-01-02 07:52)
Motor listo para copiar en proyectos/2027-01-02-0752-52-semanas-dolares (pop.js y marranito). El render de 89 s tarda 9 minutos y sale de 145 MB: reduce el mp4 antes de subir con `ffmpeg -i x.mp4 -c:v libx264 -preset veryfast -crf 21 -maxrate 8M -bufsize 16M -c:a copy -movflags +faststart y.mp4` (límite: 95 MB).

## Música y sonidos nuevos (2027-01-01 21:52)
"animo": "ragtime" = banda de los años 30 a 120 pulsos (rubber-hose). "chip" = consola (pixel-rpg). Eventos nuevos: boing, wood, ding.

## Caricatura años 50 (2027-01-02 10:52)
Motor listo en proyectos/2027-01-02-1052-26-cheques: toon.js (trazo), Beto (personaje con gorra), chk (cheque), jar (frasco), coin. Render de 77 s: 5 minutos, 49 MB.

## Pizarra de tiza (2027-01-02 13:52)
Motor listo en proyectos/2027-01-02-1352-7-dias: tiza.js (letra de un trazo que se escribe sola con tildes, grano, salón), hen (gallina), fox (zorro), egg (huevo con cifra), basket (canasta) y 3 transiciones (borrar, pizarrón que sube, barrido). La letra EMS sale del paquete npm hersheytext (svg_fonts, OFL).
