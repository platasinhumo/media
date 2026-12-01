# Métricas · Plata Sin Humo

Fuente: Buffer `list_posts` con `includeMetrics` (las métricas se actualizan cada día y pueden ir hasta 24 h atrasadas). Solo cuentan posts con 72 h o más. Sección nueva arriba en cada revisión de martes.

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
