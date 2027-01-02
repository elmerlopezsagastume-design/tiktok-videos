> DESDE 2027-01-01 19:42 (pedido de Elmer): nicho único = TRUCOS PARA TENER MÁS DINERO, con la estructura del reto de 52 semanas y un estilo Lemo distinto en cada video, sin 3D. Ideas en agente/ideas-dinero.md. Lo de abajo es historial: no guía temas ni estilo.

# Inspiración y lo que funciona

## Sección "Inspiración" de TikTok Studio (capturas de Elmer)
- 2026-12-25: "Publicaciones populares" mostró noticias con rostro o foto real y titular de curiosidad en la portada (Franceinfo), recetas con resultado vistoso en la portada, y una noticia de dinero: "un banco central recomienda guardar efectivo en casa por riesgo de ciberataques" (86K likes). Patrón a seguir: NOTICIA DE DINERO QUE AFECTA A LA GENTE + titular de portada con curiosidad ("¿Por qué...?", "El banco recomienda...") + foto o dato concreto. Esas publicaciones eran en francés: tomar el formato, no el idioma.

## Monetización
- 2026-12-25: Elmer confirmó que la cuenta YA está en Creator Rewards. Lo que importa ahora: cada video original y de calidad (evitar que parezca diapositiva), más de 1 minuto, y vistas de países del programa (EE. UU., México, etc.) de más de 5 segundos.

## Resultados propios
- 2026-12-25 08:59 [es] Gastos hormiga (voz robótica): 42 vistas y 2 likes en los primeros 15 minutos.

## Portadas y títulos (pedido de Elmer, 2026-12-25)
- Elmer se quejó: las portadas salían casi vacías (fondo verde) y nada llamativas. TikTok usa el PRIMER CUADRO como portada.
- Desde ahora render.py dibuja una portada el primer segundo: cinta roja con la serie/tema, emoji gigante y titular enorme (máx. 7 palabras) con 1 o 2 palabras clave en amarillo. Siempre poner "portada" en el guion con un titular de curiosidad o contraste ("Se quemó dos veces y casi quiebra").

## Estilo 3D (pedido de Elmer, 2026-12-25)
- Elmer mostró una cuenta con millones de vistas: cada escena es un mundo animado 3D a pantalla completa (personajes tipo muñeco, lugares), texto mínimo arriba y subtítulos. Quiere ese estilo.
- Desde ahora TODAS las escenas llevan "escena3d" (ver agente/escenas3d/mundo.html). Elegir el set que cuente la escena (fuego = incendio, grafica baja = crisis, escenario + confeti = éxito, banco + triste = rechazo, garaje = inicio humilde, mundo = presencia global). Variar cámara y set entre escenas seguidas.
- CÓMO GENERARLO (importante para las corridas): el render 3D tarda 12 a 15 minutos, más que el límite de un comando. Córrelo en segundo plano:
  `nohup python3 agente/render.py guiones/ARCHIVO.json videos/ARCHIVO.mp4 > /tmp/render.log 2>&1 &` y revisa /tmp/render.log cada 5 minutos (sleep 300) hasta que salga "VOZ: ..." y la duración.
  Formato de cada escena: "escena3d": {"set","efecto","camara","cielo","pose","letrero","direccion"} (lista de opciones al inicio de agente/render.py; ejemplo completo: guiones/2026-12-25-1452-lego.json). La portada lleva también "escena3d" (la escena más dramática). En "letrero" solo años o palabras, nunca marcas.
  Revisa el cuadro 0 (portada) y 3 cuadros más. Si el 3D falla dos veces, quita "escena3d" y publica con la portada simple, y avísale a Elmer.

## Aprendido 2026-12-25 (corrida 20:52)
- Primer día con 3D: Nike 121 vistas, Airbnb 105, LEGO 87, Netflix (en) 65; casi 0 likes y 0 comentarios. Tiempo promedio visto solo 5 a 9 s (Airbnb el mejor, 9 s, con gancho concreto y raro: "colchones inflables" + "vendieron cereal").
- Patrón para mañana: el gancho de los primeros 2 s debe ser un objeto o dato raro y visual (no solo "empezó en un garaje"); escena 1 más corta (1 frase) y que la portada prometa un giro concreto. Probar también formatos de crecimiento (dato de dinero que afecta a la gente) para comparar retención.

## Público objetivo y cantidad (pedido de Elmer, 2026-12-26)
- Bajamos de 6 a 3 videos al día (9:52 y 13:52 en español, 19:52 en inglés, hora de Guatemala) para subir la calidad y el RPM.
- Nada local: cifras SIEMPRE en dólares (nunca quetzales), nada de leyes, salarios ni noticias de Guatemala, sin #guatemala. Temas que le interesen a cualquier nacionalidad.
- Meta: público de ESTADOS UNIDOS. En español, para hispanos en EE. UU. (el grupo que más usa TikTok allá: 49% según Pew): crédito/credit score, deudas de tarjeta, renta y costo de la vida, fondo de emergencia, taxes y reembolso, enviar dinero a la familia sin perder en comisiones, side hustles, historias de latinos emprendedores.
- Hashtags con más vistas del nicho (virlo.ai, semana al 25-dic-2026): #finance #investing #personalfinance #moneytok #moneytips #savingmoney. Mezclar 1 o 2 amplios (#fyp / #parati) con los del nicho; en español #finanzaspersonales #dinero #educacionfinanciera #latinosenusa #hispanosenusa.
- Datos al 26-dic: las historias "Cómo empezaron" traen unas 240 vistas cada una; los de crecimiento con temas de Guatemala, entre 20 y 128.

## Aprendido 2026-12-26 (corrida 19:52)
- Mejor retención del día: "¿Q1 millón o 1 centavo?" (formato ¿qué eliges? + cálculo día a día) con 9.9 s promedio, aunque con menos vistas (83, aún nuevo). Netflix en inglés sigue con más vistas (256). Todos casi sin likes ni comentarios: el cierre necesita una pregunta de A o B muy fácil de contestar.
- Hashtags top (Virlo, 7 días al 25-dic): #finance 30.9M, #investing 21.3M, #personalfinance 20.6M, #moneytok 7M, #moneytips 6.9M, #savingmoney 4M.
- Patrón para mañana: "matemática de dinero" con un número sorprendente en la portada (año o cifra en dólares) + giro a la mitad ("después de un año todavía debes...") + cierre A o B. Hoy se probó en inglés con deuda navideña (LendingTree dic-2026: 26% con deuda, promedio $1,240).

## Plan para volverse viral (pedido de Elmer, 2026-12-26 noche)
- Elmer: "ningún video se ha vuelto viral; quiero que se hagan con todo para que tengan millones de vistas". Datos: la gente ve 5 a 10 s de videos de ~100 s y solo ~1% los termina. Eso es lo que frena.
- Elmer aprobó bajar la duración a 61-75 s (nunca menos de 61: Creator Rewards pide más de 1 minuto). 12 a 16 escenas de 3 a 6 s.
- render.py ya está ajustado: la portada dura 0.5 s (antes 1 s), voz un poco más rápida (+14%) y menos silencio entre escenas.
- Reglas: gancho dicho y escrito en el segundo 0 (sin saludo); un bucle abierto en la escena 1 que se cierra al final; un dato nuevo en cada escena; giro hacia los 30 s; final que conecta con el inicio para que se repita; cierre con pregunta de A o B que se contesta con una palabra; temas que cualquiera entiende en 1 segundo.
- Metas por video: más de 15 s de promedio visto y más de 10% de vistas completas. Si un formato las pasa, repetirlo como serie.

## Nuevo público: inmigrantes hispanos en EE. UU., todo en español (pedido de Elmer, 2026-12-26 noche)
- Los 3 videos del día van en español para hispanos que viven en EE. UU.: emocionales para mandar a la familia (19:52), historias de éxito/Cómo empezaron (13:52), dinero que les sirve o curiosidades (9:52). Nada de política ni de temas migratorios legales.
- Primer video: "Pasaste Navidad lejos de casa" (guiones/2026-12-26-2220-lejos-de-casa.json): gancho "si pasaste estas fiestas lejos de casa, este video es para ti", bucle "al final te digo lo que tu familia casi nunca te dice", giro con el récord de remesas de 2025 (BID: más de $173 mil millones) y cierre "Gracias, estamos orgullosos de ti" + "mándaselo a quien extrañas" + "¿de qué país eres?".

## Normas para monetizar (Creator Rewards) — Elmer pidió recordarlas siempre
- Más de 1 minuto (por eso 61-75 s), público ("Todo el mundo"), 100% original (voz, 3D y música propios; nada de clips, fotos, música ni logos de terceros), etiqueta de IA activada, nada engañoso, sin violencia, política, salud ni temas sensibles, y que cumpla las Normas de la Comunidad.

## Banco de ganchos para que lo vean hasta el final
- "Si [situación que vive el espectador], este video es para ti."
- "Quédate hasta el final: hay algo que [tu familia / casi nadie] te dice."
- "Esto le pasa a casi todos los que [envían dinero / pagan renta / llegaron con poco]."
- "Llegó con [poco dinero] y hoy [logro]. Lo que hizo al principio te va a sorprender."
- "¿Sabías que [dato que da orgullo de la comunidad]?"
- "Si mandas dinero a tu familia, podrías estar perdiendo [$] sin saberlo."
- Giro a los ~30 s: "Pero mira esto..." / "Y aquí viene lo que nadie cuenta..."

## Decisión de Elmer (2026-12-27 tarde)
- Seguimos con el mismo nicho (inmigrantes hispanos en EE. UU., en español). Si en unas 2 semanas no mejora (promedio visto < 15 s, vistas completas < 10%, sin compartidos), se cambia de nicho. Opciones ya habladas: "¿Qué pasaría si...?" en 3D, curiosidades, historias animadas con giro, o detailing de autos (con clips de un generador de video con IA o grabados por Elmer).
- Datos al 27-dic: todos los videos se quedan en ~240-270 vistas; el mejor promedio visto fue el del centavo (12.4 s, formato "¿cuál eliges?"). Repetir ese formato con temas de dinero para hispanos en EE. UU.
- Elmer dice que en su configuración los videos aparecen en "Todo el mundo": el freno es la retención de los primeros segundos, no la privacidad.

## Perfil y portadas (pedido de Elmer, 2026-12-27 tarde)
- Perfil: 15.6 mil seguidores pero ~250 vistas por video: los seguidores vienen de otro contenido (reacciones). Se le recomendó a Elmer cambiar el nombre a "Lejos de Casa | Latinos en USA", la bio a "Historias, dinero y nostalgia para latinos en USA 🇺🇸 Video nuevo cada día. ¿De qué país eres? 👇", poner agente/perfil/foto-perfil-lejos-de-casa.png de foto y pasar a "Solo tú" los videos viejos con quetzales o en inglés.
- Portadas: el perfil recorta la miniatura al centro y el contador de vistas tapaba el titular. render.py ahora pone el titular al centro (Y_TITULAR = 1080) con una banda oscura detrás.
- La portada de 4 de 6 videos era la misma bolsa de dinero (set "dinero"). Desde ahora la escena3d de la portada no repite el set de la portada del video anterior, y "dinero" se usa como máximo 1 de cada 3 portadas.

## Aprendido 2026-12-27 (corrida 19:52)
- Los 2 videos nuevos del nicho van peor al inicio: comisión de remesas 130 vistas y 3.2 s promedio; WhatsApp 80 vistas y 4.2 s (pocas horas). "Lejos de casa" (emocional) sigue siendo el mejor del nicho: 255 vistas, 7.6 s. Ninguno tiene compartidos todavía; Windsor no da países de público.
- Lectura: el gancho de dinero con explicación ("la comisión barata te engaña") no engancha; lo emocional y lo de fechas (Navidad, Año Nuevo) sí retiene más. Patrón para mañana: ganchos de 1 frase con situación que el espectador vive HOY (Año Nuevo lejos, primer año aquí) y portada con hora/fecha; en dinero, volver al formato "¿cuál eliges?" con número grande en la portada.

## Cambio de estrategia (pedido de Elmer, 2026-12-28 madrugada)
- 6 videos diarios (7:52, 10:52, 13:52, 16:52, 19:52 y 21:52, hora de Guatemala) para tener constancia.
- Se alternan los días: día EXPLICATIVO ("Hazlo en casa, paso a paso" y "¿Cómo se hace?") y día de COMUNIDAD (inmigrantes hispanos en EE. UU., la temática anterior). Día explicativo = número de día (date.toordinal()) par; el 2026-12-28 es el primero.
- Ejemplo que mandó Elmer: @nelito1mxn "Nelito1" (128 mil seguidores, videos de 48 mil a 2 millones de vistas): un maestro de obra en 3D que arma cosas útiles para la casa (polea con cubetas, cajonera, tortillera, carrito, palapa, ventana-mostrador). Bio: "Tu casa, explicada paso a paso". Funciona porque el resultado se promete al inicio y se ve armarse pieza por pieza hasta el final. Tomar el FORMATO, nunca su personaje (casco amarillo, overol azul) ni su marca.
- Nuevo set 3D "obra" en mundo.html: el maestro propio (gorra verde, camisa naranja, cinturón de herramientas) y un proyecto que se arma paso a paso. "proyecto": polea, repisa, carrito, banco, macetero, cajonera, mesa, tortillas; "paso": 0 = materiales, k = llega la pieza k, "final" = terminado; "lugar": patio o interior. Si un proyecto no existe, se agrega a PROYECTOS en mundo.html y se prueba con `node render3d.js --foto`.

## Serie "Mi país en 3 detalles" (pedido de Elmer, 2026-12-28 10:52; manda sobre el reparto del día)
- Elmer mandó el "Plan creado con IA" de TikTok para la tendencia "Mi país" y pidió tomarlo en cuenta y que AL MENOS 2 videos de HOY (2026-12-28) lo sigan: los de las 19:52 y 21:52 van con este formato, aunque sea día explicativo.
- Ángulo: "Mi país" como contraste, tradición vs. vida diaria, o un día completo con 3 detalles que solo allá se entienden. Título modelo: "Mi país en 15s: 3 detalles que me rompen el corazón". Adaptado: "3 detalles de mi país que aquí nadie entiende", "Mi país vs. mi vida en USA: 3 detalles". Que sean detalles que comparten muchos países latinos (la tienda de la esquina, el pan de la tarde, la mamá que pregunta si ya comiste, la música del vecino el domingo...), sin favorecer a un país, y cierre con "¿De qué país eres?". Si das un dato, que tenga fuente.
- Las 3 cosas van numeradas (DETALLE 1, 2, 3); el gancho promete los 3 y el tercero es el que "rompe el corazón" (bucle abierto hasta el final). Escenas 3D: casa, ciudad, tienda, mundo; letreros "DETALLE 1"... (sin banderas).
- Hashtags: #mipais (143 mil publicaciones) y #cultura (3 millones) + los de comunidad (#latinosenusa #hispanosenusa #parati #fyp). #vidadiaria sirve si el video es de un día completo.
- NO usar el sonido sugerido por TikTok ("original sound - reencuentrotv", es de otra cuenta), ni marchas, banderas o política, que salen en algunos ejemplos de la tendencia. Duración de 61 a 75 s, nunca 15 s.
- En los días de COMUNIDAD que siguen, el video de las 21:52 también es de esta serie; el de las 19:52 sigue siendo emocional. Si retiene bien, se hace más.

## Aprendido 2026-12-28 (corrida 21:52, primer día explicativo)
- Explicativos de hoy (datos con ~2 h de retraso): huerto 245 vistas/4.4 s, carrito 244/3.2 s, tortillas 154/2.8 s (el peor: el gancho de receta no detiene), banco 90/6.4 s (mejor promedio y 1% completas), repisa 58/4.0 s. Cero compartidos. Comunidad de ayer: Año Nuevo lejos 249/5.8 s con 2.3% completas (la mejor tasa completa de la semana), lejos de casa 258/7.3 s.
- Lectura: lo emocional de comunidad sigue reteniendo más que "Hazlo en casa"; dentro de lo explicativo, el banco (proyecto con medida exacta y "que no cojee") retuvo mejor que receta o carrito. "Mi país" de las 19:52 aún sin datos. Mañana (comunidad): ganchos de situación que se vive HOY y fechas (Año Nuevo), y en el 21:52 "Mi país" con detalles por hora del día (formato "domingo en mi país").

## Aprendido 2026-12-29 (corrida 21:52, día de comunidad)
- Ganador de la semana: "Un domingo en mi país" (Mi país por horas del día): 257 vistas, 8.9 s promedio, 2.2% completas, 11 likes y 2 guardados; el "3 detalles" de contraste quedó en 5.8 s. Hoy (comunidad, datos con ~2 h de retraso): ahorro $20 o $200 250/6.3 s, si fueran un país 130/6.3 s, Pollo Campero 145/6.0 s, Tapatío 59/6.6 s y 1.6% completas. Comunidad retiene ~6 s, contra ~4 s de los explicativos de ayer. Cero compartidos en todo.
- Patrón: "Mi país" por horas (7 AM, 10 AM, 1 PM...) con un "aquí" en contraste es el formato que más retiene: hacerlo serie (hoy "Un 31 de diciembre en mi país"). Ningún video pasa aún 15 s ni 10%: falta un gancho visual más fuerte en el segundo 0.

## Cambio a humor y variedad (pedido de Elmer, 2026-12-30 11:20)
- Los 15.6 mil seguidores llegaron por reacciones a videos de Brincos Dieras (comedia): por eso lo explicativo y de comunidad no les llega. Elmer pidió tomar ese humor como BASE: stand-up latino de observación (mamá, suegra, pareja, compadres, fiestas, trabajo, primer invierno en USA), remate cada 5 a 8 s, 100% original (nunca sus chistes, frases, nombre, voz, imagen ni un payaso parecido).
- Un seguidor le dijo a Elmer: "todos los videos parecen el mismo, no tienen diferencial". Desde ahora cada video cambia voz (render.py acepta "voz_neural" y "velocidad" en el guion), personaje ("persona" en escena3d), sets y estructura respecto al anterior.
- Reparto nuevo: 7:52, 13:52 y 19:52 humor; 10:52 y 16:52 según el tipo de día; 21:52 "Mi país por horas".

## Calidad de cine: las 8 técnicas (video de @ninodirector que mandó Elmer, 2026-12-30)
- Ya están en mundo.html: 1) tela que ondea (capa/delantal/bufanda en "persona", telones, banderines, tendedero); 2) edificios procedurales (base, cornisas, repisas, marcos, toldos, tinacos); 3) personajes con esqueleto (hombro-codo, cadera-rodilla, respiración, parpadeo; poses nuevas hablando, riendo, sorprendido); 4) PBR con mapa de entorno; 5) emisivos con halo de noche; 6) niebla volumétrica y haces de luz; 7) lluvia de cine con gotas junto a la cámara y salpicadas; 8) reflejos planares en piso mojado.
- Formato del mismo video: contador por escena ("contador": "3/8"), número que baja hasta el final ("marcador" en el guion) y cierre con palabra para comentar. Cámara nueva "primerplano" para el comediante.

## Look de cine en TODOS los videos (pedido de Elmer, 2026-12-30 14:30: "con esos cambios que menciona el video quiero todos los demás")
- Video de referencia: @ninodirector, "8 técnicas" (tela, geometría procedural, esqueleto, PBR, emisivos, niebla volumétrica, lluvia, reflejos planares), con una ciudad de noche, lluvia, letreros de neón, reflectores en la niebla y la cámara bajando desde lo alto. Su personaje es Batman: NUNCA lo copies, ni ningún personaje con derechos; solo la técnica y el look.
- mundo.html ya aplica todo por defecto: el protagonista siempre lleva tela (bufanda, o la capa o el delantal que pida el guion) y los demás a veces; niebla y bruma en todos los exteriores (más fuerte de noche); halos en noche y atardecer; reflejos de piso mojado en noche y atardecer, y en "ciudad" también de día; y un post de cine en cada cuadro: profundidad de campo, brillo, gradación cálida/fría, viñeta y grano. Para apagar algo en una escena: "niebla": false, "reflejos": false o "cine": false.
- Cámara nueva "descenso" (grúa que baja de lo alto a la calle, como en el video): úsala en la escena 1 o en la portada al menos 1 de cada 2 videos. "primerplano" sirve para el comediante.
- En cada guion: al menos 4 escenas con cielo "noche" o "atardecer" y, cuando haya exteriores, 2 o más con "efecto": "lluvia" o cielo "tormenta" (el look que más luce); al menos una toma de "ciudad" de noche con lluvia si el tema lo permite. Usa "contador" ("1/8", "2/8"...) cuando el video tenga puntos numerados, y "marcador" (número que baja hasta el final) para retener. Cierre con "Comenta PALABRA" además del "sígueme".
- Sigue valiendo la variedad: no repitas la misma combinación de set, cielo y cámara de una escena a la siguiente, ni la portada del video anterior.

## Aprendido 2026-12-30 (corrida 21:52, día explicativo + humor)
- Ganador otra vez: "Un 31 de diciembre en mi país" (por horas): 244 vistas, 9.3 s promedio y 2.7% completas, la mejor marca de la cuenta; le sigue "Un domingo en mi país" (8.8 s). El humor nuevo arrancó bien: fiesta a las 8 con 162 vistas y 7.4 s en pocas horas (cábalas aún sin datos). Explicativos de hoy: mesa 254/6.0 s, sodas 206/3.6 s (el peor: el truco no detiene), zapatera 92/6.1 s. Cero compartidos en todo; datos de Windsor con ~8 h de caché y sin comentarios.
- Patrón: "Mi país" por horas + humor de situación familiar es lo que más retiene; lo explicativo de "truco" se cae en el segundo 3. Mañana (comunidad, 31 dic): humor de Año Nuevo en los 3 de humor, y en el 21:52 "Mi país" por horas otra vez con un día distinto (1 de enero ya se usó).

## Aprendido 2026-12-31 (corrida 21:52, día de comunidad + humor)
- Récord otra vez para "Mi país" por horas: "Un 1 de enero en mi país" 256 vistas, 10.9 s promedio y 2.9% completas (la mejor marca de la cuenta, tercer día seguido que gana). Hoy (datos con pocas horas): propósitos 123/3.5 s (el peor: el gancho de "propósitos" es muy visto), 12 uvas 210/5.8 s y 1.7% completas con 1 compartido (el primero en días), una sola cosita 232/4.4 s y 6 likes, Northgate 74/6.7 s y 2.7%, tres veces 96/5.7 s. Sin comentarios en Windsor.
- Patrón: la nostalgia concreta por horas + contraste "aquí" retiene el doble que el humor; el humor junta más likes pero se cae antes de los 6 s. Mañana (día explicativo, 1 de enero): en humor, abrir con la situación más visual en el segundo 0 (no con la idea general); el 21:52 sigue con "Mi país" por horas en días distintos (hoy: un día de lluvia, tendencia de nostalgia "éramos millonarios y no lo sabíamos").
