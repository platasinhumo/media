# Estado · Plata Sin Humo

## Ahora
- Programado en Buffer (TikTok, Instagram Reel, YouTube Short) hasta: **8-dic-2026, 12:00** (7 programados por canal). Specs, cálculos y copys del 5 al 8-dic en `produccion/2026-12-01-nube/`.
- **Desde el 9-dic, kit v4** (ver OPERACION.md). Siguiente: 9-dic **recibo, fondo verde** (spec listo: `kit/ejemplos_v4/recibo_navidad.json`, Navidad a 12 cuotas) · 10-dic **quiz, fondo crema** (spec listo: `kit/ejemplos_v4/quiz_matricula.json`, matrícula) · 11-dic **recibo, fondo ink** (tema nuevo). Actualiza esta línea en cada sesión.
- Experimento en curso: E1 (1 a 7-dic). E2 cambió el 1-dic: ahora es formato v4 vs v3, del 9 al 15-dic (el 8-dic, ya programado, cuenta como v3).
- Facebook: sin publicar desde el 10-nov (decisión en DECISIONES.md).
- Videos: 31,7 s desde el 28-nov (antes 17 s y no se alcanzaban a leer).

## Sesiones
Martes y viernes, 1:40 p. m. hora Bogotá, en la nube (tarea programada de Claude Code con este repo conectado).

## Registro (lo más reciente arriba)
- 1-dic (chat, tarde): con el dueño se decidió el kit v4 (movimiento desde el frame 0, formatos recibo y quiz, fondos verde/crema/ink). Kit y dos ejemplos probados en `kit/`. Arranca el 9-dic. Ver DECISIONES.md.
- 1-dic (nube, martes): verificado 27-nov a 1-dic `sent` en los 3 canales, sin errores (confirmado el pendiente: los primeros videos alojados en GitHub salieron bien). Métricas en METRICAS.md. Producidos y programados 5 al 8-dic (garantía extendida, viaje a cuotas, plata quieta, tarjeta del almacén); 12 posts `scheduled`, durationMs 31700, URL 200. No había mp4 anteriores al 28-nov que borrar. Nota de entorno: el `python3` de la nube traía un Pillow roto; se resolvió con `python3 -m pip install --break-system-packages --ignore-installed pillow numpy`.
- 27-nov (nube, viernes): primera sesión con el repo conectado. Verificado: 24 al 27-nov `sent` en los 3 canales, sin errores. Horizonte ya cubierto hasta el 4-dic (7 posts programados por canal, durationMs 31700); las 7 URL de `v/` responden 200. No se produjo ni programó nada nuevo; no había mp4 viejos que borrar.
- 27-nov (chat): la sesión en la nube de hoy no produjo nada porque no tenía acceso al repo privado. Se migró todo a este repo público y se creó una tarea nueva con el repo conectado. Videos del 28 al 30-nov rehechos a 31,7 s y cambiados en Buffer; del 1 al 4-dic producidos y programados (préstamo en app, suscripciones, seguro del crédito, remesas).
- 24-nov (chat): migración a la nube. Revisión de 95 posts (METRICAS.md), decisión de arquitectura GitHub + Buffer (DECISIONES.md), manual (OPERACION.md), experimentos (EXPERIMENTOS.md). Lo programado del 25 al 27-nov quedó con videos en Drive (última vez que se usa Drive).
- 13 al 24-nov: Buffer conectado; TikTok, IG y YouTube por API.
- 25-oct al 12-nov: Metricool + Chrome + TikTok Studio + Business Suite (retirado).

## Pendientes
- Dueño: elegir herramienta de lista de correo cuando haya tracción (no antes de 1.000 seguidores en TikTok).
- Claude (viernes 4-dic): producir 9 al 11-dic con el kit v4. 9 y 10-dic: usar los specs de `kit/ejemplos_v4/` tal cual (ya revisados; cifras en `kit/ejemplos_v4/calculo.py`), con su carpeta en `produccion/`. 11-dic: recibo nuevo con fondo ink. Martes 8-dic: primera lectura de E1 (posts 1 al 5-dic con 72 h) y producir del 12 al 15-dic alternando quiz/recibo.
