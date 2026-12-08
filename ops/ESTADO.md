# Estado · Plata Sin Humo

## Ahora
- Programado en Buffer (TikTok, Instagram Reel, YouTube Short) hasta: **15-dic-2026, 12:00** (7 programados por canal). Specs, cálculos y copys: 9 al 11-dic en `produccion/2026-12-04-nube/`, 12 al 15-dic en `produccion/2026-12-08-nube/`.
- **Kit v4 desde el 9-dic** (ver OPERACION.md). Hechos: 9-dic recibo/verde, 10 quiz/crema, 11 recibo/ink, 12 quiz/verde (cuotas sin interés), 13 recibo/crema (boletas), 14 quiz/ink (cobro en tu moneda), 15 recibo/verde (celular gratis). Siguiente: 16-dic **quiz, fondo crema** · 17-dic recibo/ink · 18-dic quiz/verde · 19-dic recibo/crema. Actualiza esta línea en cada sesión.
- Experimento en curso: E2 (v4 vs v3), del 9 al 15-dic. E1 leído el 8-dic: sin ganador (ver METRICAS.md). E3 (gancho afirmación vs pregunta, dentro de v4) arranca el 16-dic: días pares A, impares B.
- Facebook: sin publicar desde el 10-nov (decisión en DECISIONES.md).
- Videos: 31,7 s desde el 28-nov (antes 17 s y no se alcanzaban a leer).

## Sesiones
Martes y viernes, 1:40 p. m. hora Bogotá, en la nube (tarea programada de Claude Code con este repo conectado).

## Registro (lo más reciente arriba)
- 8-dic (nube, martes): verificado 4 al 8-dic `sent` en los 3 canales, sin errores. Métricas en METRICAS.md (E1: mediana TikTok 103, 0 compartidos; sin ganador, confundido con el largo de 31,7 s). Producidos y programados 12 al 15-dic con kit v4: 12 posts `scheduled`, durationMs 23000/22000/23000/22000, URL 200 con tamaño igual al local. Corregido en revisión visual: títulos de opciones del quiz 12-dic se montaban sobre el detalle y dos notas de `revela` caían en el tercio de abajo (títulos acortados). Borrados de `v/` los mp4 del 1 al 4-dic. Nota Buffer: `upload_asset` respondió "requiere permisos adicionales"; `create_post` con `assets[{video:{url}}]` sigue funcionando, así que no bloqueó nada.
- 4-dic (nube, viernes): verificado 1 al 4-dic `sent` en los 3 canales, sin errores. Producidos y programados 9 al 11-dic con kit v4 (primeros v4): 9 posts `scheduled`, durationMs 21500/23000/22000, URL 200. Los ejemplos de `kit/ejemplos_v4/` no cumplían la regla de legibilidad en 3 escenas: se recortó texto (sin bajar `dur`) y se actualizaron los ejemplos; nuevo `kit/legibilidad.py`. Borrados de `v/` los mp4 del 28 al 30-nov. Nota: la sesión arrancó en una rama `claude/...`; el push se hizo con `git push origin HEAD:main`.
- 1-dic (chat, tarde): con el dueño se decidió el kit v4 (movimiento desde el frame 0, formatos recibo y quiz, fondos verde/crema/ink). Kit y dos ejemplos probados en `kit/`. Arranca el 9-dic. Ver DECISIONES.md.
- 1-dic (nube, martes): verificado 27-nov a 1-dic `sent` en los 3 canales, sin errores (confirmado el pendiente: los primeros videos alojados en GitHub salieron bien). Métricas en METRICAS.md. Producidos y programados 5 al 8-dic (garantía extendida, viaje a cuotas, plata quieta, tarjeta del almacén); 12 posts `scheduled`, durationMs 31700, URL 200. No había mp4 anteriores al 28-nov que borrar. Nota de entorno: el `python3` de la nube traía un Pillow roto; se resolvió con `python3 -m pip install --break-system-packages --ignore-installed pillow numpy`.
- 27-nov (nube, viernes): primera sesión con el repo conectado. Verificado: 24 al 27-nov `sent` en los 3 canales, sin errores. Horizonte ya cubierto hasta el 4-dic (7 posts programados por canal, durationMs 31700); las 7 URL de `v/` responden 200. No se produjo ni programó nada nuevo; no había mp4 viejos que borrar.
- 27-nov (chat): la sesión en la nube de hoy no produjo nada porque no tenía acceso al repo privado. Se migró todo a este repo público y se creó una tarea nueva con el repo conectado. Videos del 28 al 30-nov rehechos a 31,7 s y cambiados en Buffer; del 1 al 4-dic producidos y programados (préstamo en app, suscripciones, seguro del crédito, remesas).
- 24-nov (chat): migración a la nube. Revisión de 95 posts (METRICAS.md), decisión de arquitectura GitHub + Buffer (DECISIONES.md), manual (OPERACION.md), experimentos (EXPERIMENTOS.md). Lo programado del 25 al 27-nov quedó con videos en Drive (última vez que se usa Drive).
- 13 al 24-nov: Buffer conectado; TikTok, IG y YouTube por API.
- 25-oct al 12-nov: Metricool + Chrome + TikTok Studio + Business Suite (retirado).

## Pendientes
- Dueño: elegir herramienta de lista de correo cuando haya tracción (no antes de 1.000 seguidores en TikTok).
- Claude (martes 15-dic): mirada temprana a E2 (9 al 12-dic con 72 h: segundos vistos y % visto vs v3) y producir del 16 al 22-dic con E3 (pares A afirmación con cifra, impares B pregunta), 16-dic quiz/crema. Prima de diciembre se puede usar desde el 17-dic. Lectura completa de E2 el 22-dic.
- Dueño (solo si algún día falla `create_post` con URL): reconectar Buffer con permiso de subir archivos (`upload_asset` hoy pide permisos adicionales).
