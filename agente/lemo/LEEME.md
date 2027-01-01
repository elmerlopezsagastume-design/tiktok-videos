# Kit Lemo-Opuscar para TikTok vertical (1080x1920, 30 fps)
Probado el 2027-01-01. Instalar + voz + música + render de 90 s: unos 5 minutos. La primera mezcla baja 414 MB de instrumentos.

## Pasos
1. `. agente/lemo/preparar.sh` (deja LIB, PY y PATH; repetirlo en cada comando de Bash nuevo, es rápido la segunda vez).
2. Estilo ÚNICO desde el 2027-01-01 (pedido de Elmer): el diseño del video de la FIFA, `visual-investigation`. Lee `$LIB/styles/visual-investigation/STYLE.md` y mira el ejemplo.
3. Copia `ejemplo/` a `proyectos/<nombre>/`. Conserva el diseño: fondo casi negro, tipografías, rojo #FF4A2E solo para señalar, cifras enormes, fotos en blanco y negro con etiqueta de fuente, círculo rojo, tarjeta de documento, contador de años, puntos, mapa de evidencias final, subtítulos y portada. Cambia guion, datos, fotos y dibujos; combina las escenas en otro orden para que no sea el mismo video con otro nombre.
4. `$PY agente/lemo/voz.py proyectos/<nombre>` crea `film.json` e imprime DURACION (debe dar 61 a 95).
5. `sh agente/lemo/cuadros.sh proyectos/<nombre> /tmp/hoja.jpg 0 2 6 10 ...` y revisa la hoja con Read. Corrige antes del render.
6. `sh agente/lemo/producir.sh proyectos/<nombre> videos/<archivo>.mp4`

## Contrato de index.html
`window.DUR`, `window.render(t)` (todo depende solo de t; azar con semilla), `window.EV` (eventos de sonido: cut, paper, ring, hit, tick, pop, rewind, silencio), `window.READY=true`.
Los tiempos salen de `film.json`: `at('l02',1)` = momento en que se dice la parte 1 de la línea l02. `S('l03')` = inicio de escena. Cada id de línea usado en el html debe existir en guion.json.

## Zona segura de TikTok
Contenido importante entre x 70-950 y y 170-1330. Subtítulos en y 1440. Debajo de 1550 y a la derecha de 960 tapan los botones.
Movimiento constante: ninguna imagen quieta más de 3 s (acercamiento, círculo, cifra que sube, corte). Paneles grandes: ocupan casi toda la zona segura, sin huecos negros entre ellos.
Portada en t < 0.6: etiqueta, titular enorme y la escena más llamativa de fondo.

## Fotos y película reales
Solo dominio público, CC0 o CC BY (con crédito en pantalla y en el caption). Nada con NC, ND, SA, ni logotipos. Si Wikimedia responde 429, respeta su espera: no insistas; usa dibujo marcado como "ESQUEMA".
Nunca pongas la foto de alguien de modo que parezca acusado de algo que no se le atribuye.
