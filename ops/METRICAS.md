# Métricas · Plata Sin Humo

Fuente: Buffer `list_posts` con `includeMetrics` (las métricas se actualizan cada día y pueden ir hasta 24 h atrasadas). Solo cuentan posts con 72 h o más. Sección nueva arriba en cada revisión de martes.

## Lectura con el navegador · domingo 13-dic-2026 (TikTok Studio, datos que Buffer no da)
- **Seguidores TikTok: 33 en total** (+1 en 7 días). TikTok no muestra edad, país ni horas activas por debajo de 100 seguidores.
- Últimos 7 días: 1.800 vistas (−5,9 %), 4 me gusta, 1 comentario, **0 compartidos**, 1 visita al perfil.
- Fuente de tráfico: Para ti 93,1 %, **Búsqueda 6,5 %**, perfil 0,3 %. Consultas: “retiro efectivo tarjeta crédito” 79,8 %, “dinero efectivo” 3,4 % y variantes de “sacar plata con tarjeta”. Es el tema del carrusel del 3-nov (avance en efectivo): sigue trayendo vistas por búsqueda seis semanas después.
- E2 temprano (Buffer, sin 72 h en todos): v4 9-dic 198 vistas (1,66 s, 8 % visto), 10-dic 170 (1,85 s, 8 %), 12-dic 159 → 245 en Studio (2,63 s, 11 %, 1 comentario: primer comentario en un quiz). v3 1 al 8-dic: % visto 2–10 %, mediana ~5 %. Señal: v4 sube el % visto (por ser más corto), pero los segundos vistos siguen en ~2 s. Lectura formal el 15 y el 22-dic.
- Anomalía: TikTok del 11-dic (domicilios, recibo/ink) con 1 vista en 2 días; público, sin aviso de restricción en Studio. No se republica (un duplicado se penaliza). Si se repite, revisar qué tienen en común (fondo ink con primer cuadro casi vacío es la hipótesis).
- Decisión: regla de títulos de búsqueda (OPERACION.md) desde el 19-dic; el 19-dic ataca directo la consulta que más busca la gente.

## Revisión · martes 8-dic-2026 (posts del 24-nov al 5-dic con 72 h o más)
Script: `produccion/2026-12-08-nube/metricas_8dic.py` (métricas de Buffer al 7-dic 21:48 UTC). Buffer no da guardados de TikTok ni seguidores por post.

| Canal | Posts | Media | Mediana | Máx. |
|---|---|---|---|---|
| TikTok (24-nov a 5-dic) | 12 | 197 | 182 | 347 |
| TikTok antes de E1 (24 a 30-nov) | 7 | 253 | 285 | 347 |
| TikTok E1 (1 a 5-dic, todos v3 de 31,7 s) | 5 | 119 | 103 | 220 |
| YouTube Short | 12 | 56 | 43 | 112 |
| Instagram Reel | 12 | 4 | 4 | 8 |

Interacción: TikTok 10 me gusta, **0 compartidos**, 0 comentarios. Instagram 13 reacciones, 0 compartidos, 0 guardados. YouTube 0. Seguidores nuevos: no atribuibles con este conector.
Retención TikTok: 2,0 s vistos en promedio (igual antes y durante E1). % visto: 9,3 % en los videos de 17 s y 7,0 % en los de 31,7 s.

Top 5 TikTok: mínimo + seguir comprando (347, “Debes $2.000”) · carro 100 % financiado (320) · mínimo vs doble mínimo (296, “Solo el mínimo”) · bono de $1.000 (285, “Te llegó un bono”) · gasto hormiga (275, “¿$5 al día importan?”). Ninguno de E1 entra al top 5; el mejor de E1 fue remesas (220).

Lectura:
- E1 (situaciones concretas, sin repetir) **no mejoró**: mediana 103 contra 285 la semana anterior y 0 compartidos. Pero está confundido con el largo: todos los de E1 son de 31,7 s y los tres de 31,7 s previos (28 a 30-nov) tuvieron mediana 139. La caída coincide con el video largo, no con el tema. Los temas saturados (mínimo, carro) siguen siendo los que más vistas sacan.
- La gente sigue mirando ~2 s sin importar tema ni largo: el problema es el primer segundo. Eso es lo que ataca v4 (movimiento desde el frame 0, ~22 s).
- Métrica que manda (compartidos + guardados por 1.000 vistas): 0 por tercera semana seguida.

**Cifra clave:** mediana TikTok 103 vistas en E1 (antes 285), 0 compartidos; 2,0 s vistos en promedio.

**Decisión:** E1 no se declara ganador ni perdedor (confundido con el largo); la regla 1 se mantiene porque no hay evidencia en contra y los ganadores históricos son situaciones concretas. Como van dos semanas sin mejorar la métrica que manda, el cambio siguiente tiene que ser grande: ya lo es E2 (kit v4, formato y movimiento), que arranca mañana 9-dic y se lee el 15 (mirada temprana) y el 22-dic. Se espera ver: segundos vistos > 3 s y % visto > 15 %, mediana TikTok ≥ 200 y comentarios en los quiz.

## Revisión · martes 1-dic-2026 (posts del 17 al 28-nov con 72 h o más)
Script: `produccion/2026-12-01-nube/metricas_1dic.py`. Buffer no reporta guardados de TikTok ni seguidores por post; los seguidores nuevos no se pueden atribuir con este conector.

| Canal | Posts | Media | Mediana | Máx. |
|---|---|---|---|---|
| TikTok | 12 | 225 | 230 | 372 |
| TikTok, solo 22 al 28-nov | 7 | 260 | 275 | 372 |
| YouTube Short | 12 | 69 | 68 | 112 |
| Instagram Reel | 12 | 6 | 4 | 19 |

Interacción: TikTok 13 me gusta, **0 compartidos**, 0 comentarios. Instagram 12 reacciones, 0 compartidos, 0 guardados. YouTube 2 me gusta.

Top 5 TikTok: abono a capital, reducir plazo vs cuota (372, gancho “¿Abonas a capital?”) · carro 100 % financiado “bajo el agua” (320) · cena a 36 cuotas (314, “¿Difieres la cena…?”) · bono de $1.000 tarjeta vs ahorro (284, “Te llegó un bono”) · gasto hormiga $5/día (275, “¿$5 al día importan?”).

Lectura:
- La mediana de TikTok subió de 179 (14–22 nov) a 230, y a 275 en la última semana. Sigue sin haber compartidos: ningún video pasó la prueba inicial.
- Retención muy baja: la gente mira entre 0,8 y 3,2 s en promedio. El primer video de 31,7 s (28-nov, carro nuevo vs usado) tuvo menos vistas (108) pero la mejor retención (5,0 s). Con n=1 no se concluye nada.
- Instagram vía API sigue en ~4 vistas; YouTube estable (~70).

**Cifra clave:** mediana TikTok 230 vistas (línea base 179), 0 compartidos.

**Experimento:** E1 (situaciones concretas) empezó hoy; todavía no hay posts de E1 con 72 h. Decisión: E1 sigue sin cambios hasta el 7-dic y E2 (gancho) arranca el 8-dic como está en el calendario. Primera lectura de E1 el martes 8-dic; lectura completa el 15-dic.

## Línea base · 24-nov-2026 (26-oct a 22-nov, 95 posts)
| Canal y formato | Posts | Media de vistas | Mediana | Máx. |
|---|---|---|---|---|
| TikTok video | 25 | 166 | 153 | 394 |
| TikTok video vía Buffer (14–22 nov) | 11 | 216 | 179 | 394 |
| TikTok carrusel | 12 | 74 | 2 | 330 |
| YouTube Short | 19 | 64 | 61 | 155 |
| Instagram Reel | 17 | 18 | 9 | 108 |
| Instagram Reel vía Buffer (14–22 nov) | 11 | 8 | 7 | 22 |
| Instagram carrusel | 19 | 5 | 4 | 11 |

Total del mes: 6.645 vistas, 82 me gusta, **1 compartido, 6 guardados y 0 seguidores atribuidos a un post**.

Lectura:
- TikTok es el único canal que distribuye (63 % de las vistas). Le da a cada video una prueba de ~150–400 vistas y no lo expande: ningún video pasó la prueba.
- El cuello de botella no es la operación, es el contenido: casi nadie guarda, comparte ni sigue. Sin eso, el algoritmo no empuja.
- Instagram vía API casi no distribuye (8 vistas por Reel). YouTube es estable pero chico (~60).
- Temas repetidos: “pago mínimo” salió 6 veces y “carro financiado” 6 veces en un mes.

Top TikTok (vistas): preaprobado $3.000 (394) · tu carro cuesta $635, no $300 (339) · cena a 36 cuotas (314) · celular a 24 cuotas (188) · $10.000 al 1 % vs 8 % (186).
Fondo TikTok: deuda $5.000 con $150/mes (87) · inicial 10 vs 30 % (92) · avance en efectivo, video (92) · aumento de $200 invertido (94).
Hipótesis (n pequeño, varianza alta; no es conclusión): funcionan mejor las **situaciones concretas en el momento de decidir** (“te llegó”, “vas a diferir”, “tu carro”) que las comparaciones abstractas de porcentajes o de inversión a 20 años.

Nota 27-nov: desde el 28-nov los videos duran 31,7 s (antes 17 s). Al comparar con la línea base, tenlo en cuenta: cambió el ritmo, no solo el tema.

## Nota · 1-dic-2026 (chat): señal temprana sobre los videos de 31,7 s
Datos de Buffer a las 2 p. m. del 1-dic. TikTok: 28-nov 108 vistas (5,0 s vistos en promedio), 29-nov 138 (1,8 s), 30-nov 139 (2,1 s), contra una mediana de ~275 del 22 al 27-nov (videos de 17 s, ~2,9 s vistos). Solo el del 28-nov tiene 72 h: **no es conclusión**. Hipótesis: la gente sigue mirando ~2 s, pero sobre 31,7 s eso es ~6 % del video contra ~17 % antes, y TikTok reparte según el porcentaje visto. Por eso v4 baja a ~21 s sin acelerar la lectura (menos texto, no más rápido).
Lo que mejor ha funcionado en TikTok desde el 30-oct: preaprobado (396), abono a capital (372), carrusel del avance en efectivo (360, el mejor promedio visto de octubre-noviembre: 3,9 s), “tu carro cuesta $635” (339), carro “bajo el agua” (320), cena a 36 cuotas (314). Todos son un momento de decisión con un objeto concreto, y la mitad abren con pregunta en segunda persona. Los peores (87–94): inversión o comparaciones abstractas (aumento invertido, $150 vs $200 al mes, inicial 10 vs 30 %).
