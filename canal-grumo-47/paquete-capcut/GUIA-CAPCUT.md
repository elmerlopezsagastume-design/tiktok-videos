# Cómo armarlo en CapCut

Video de 3:05, horizontal 16:9. Los tiempos son para `voz-principal.mp3`.

1. Crea un proyecto 16:9 y pon `voz-principal.mp3` desde el segundo 0.
2. Coloca las 23 tomas según la tabla.
3. Pon los números como **superposición**, en el tiempo indicado. Tienen fondo negro: usa el modo de mezcla **Pantalla (Screen)** para que el negro desaparezca. Ya traen sonido.
4. Importa `subtitulos-principal.srt`. Si tu versión no lo permite, usa los subtítulos automáticos y corrige "Gardner", "Guinness" y "adenosina".
5. Agrega música de suspenso muy baja, de una biblioteca que permita uso comercial en YouTube.
6. Exporta en 1080p.

## Números

| Archivo | Ponlo en |
|---|---|
| numero-1-hora-17.mp4 | 0:27.7 |
| numero-2-hora-24.mp4 | 0:44.5 |
| numero-3-dia-3.mp4 | 1:35.4 |
| numero-4-hora-264.mp4 | 1:57.2 |
| numero-5-cuanto-durmio.mp4 | 2:16.9 (sincronizado con las tres preguntas y la respuesta) |

## Tomas

| Toma | Inicio | Qué se ve |
|---|---|---|
| 1 | 0:00 | Ojo cansado con el reflejo del celular |
| 2 | 0:02.5 | Hombre de 28 años en la cama, luz azul |
| 3 | 0:06 | Reloj digital muy rápido |
| 4 | 0:09 | Años 60, joven de espaldas |
| 5 | 0:15 | Reloj de pared antiguo |
| 2 otra vez | 0:21 | Hombre en la cama, más cerca |
| 6 | 0:28 | Oficina vacía de noche |
| 7 | 0:37 | La taza cae en cámara lenta |
| 8 | 0:45 | Manos en el volante, luces borrosas |
| 9 | 0:50.5 | Simulador de manejo, parpadeo lento |
| 10 | 1:02 | Café cayendo en la taza |
| 11 | 1:10 | Neuronas con destellos azules |
| 12 | 1:20 | Partículas azules acumulándose |
| 13 | 1:29 | Recibo larguísimo |
| 14 | 1:35 | Dos amigos y el joven de espaldas |
| 15 | 1:44 | Zapatos en el refrigerador |
| 16 | 1:55.5 | Pasillo de hospital que se deforma |
| 17 | 2:03 | Ojo rojo e inmóvil |
| 18 | 2:11 | Tres puertas |
| 19 | 2:25 | Se abre la primera puerta |
| 20 | 2:31 | Hojas de calendario |
| 21 | 2:38 | Hombre mayor de espaldas, de noche |
| 22 | 2:49 | Apaga el celular y se duerme |
| 23 | 2:55 | Amanecer; quédate aquí hasta el final |

Si una toma dura menos que su espacio, ponla más lenta o genera una segunda variante.

## Miniatura

- `miniatura.jpg`: lista para usar (1280x720). El ojo es una ilustración, no una foto.
- `miniatura-solo-texto.png`: solo el texto, con fondo transparente. Ponlo sobre la toma 17 si te queda más realista.

## Voces

- **Principal:** es_MX-claude-high (Piper, licencia Apache 2.0 según su ficha).
- **Alternativa masculina:** es_MX-ald-medium (Piper, Unlicense según su ficha). Tiene sus propios subtítulos y **otros tiempos**; no uses esta tabla con ella.
- `generar_voz.py` es el programa que las crea; no hace falta para CapCut. Requiere sherpa-onnx 1.12.40.
