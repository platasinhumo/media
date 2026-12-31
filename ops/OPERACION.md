# Plata Sin Humo · Manual de operación (nube)

Versión 2.1 · 1-dic-2026 (kit v4: formatos con movimiento). Versión 2 · 27-nov-2026. Este archivo manda sobre cualquier instrucción anterior. Cambio frente a la versión 1: todo vive en un solo repo público, `platasinhumo/media`, que la tarea programada trae conectado y clonado desde el inicio. Ya no se usa `add_repo` ni el repo privado `platasinhumo/operacion` (quedó archivado).

## Objetivo y forma de trabajo
Plata Sin Humo es un medio independiente de finanzas personales en español (LatAm + hispanos de EE. UU.). Muestra cuánto le cobran de más a la gente y cómo dejar de pagarlo, con números reales y sin gurús. Meta: crecer y monetizar con **cero tiempo operativo del dueño**. Claude produce, publica, mide y ajusta, **100 % en la nube**.

Independencia (regla dura): este medio no se relaciona, ni se menciona, ni se cruza con ningún otro negocio. Solo se usan el conector **Buffer** (cuenta platasinhumo@gmail.com) y este repo. Ningún otro conector.

Repo público: no escribas aquí nombres de personas, correos personales, datos de cuentas ni nada privado.

## Arquitectura (27-nov-2026)
| Pieza | Qué hace | Notas |
|---|---|---|
| `platasinhumo/media` (público) | Manual (`ops/`), kit (`kit/`), specs (`produccion/`) y los mp4 (`v/`) | La tarea lo clona al empezar; los cambios se suben con `git push` a `main` |
| Buffer (plan gratis) | Publica en TikTok, Instagram (Reel) y YouTube (Short) | 3 canales, **máx. 10 publicaciones programadas por canal a la vez** |

URL de los videos: `https://raw.githubusercontent.com/platasinhumo/media/main/v/AAAA-MM-DD.mp4`. Buffer no recibe archivos, solo URL públicas y estables hasta que publica.

IDs Buffer: organización `6af78cd6602aba223cbe5c05` · TikTok `6af78de962b70b94b02279db` · Instagram `6af7945962b70b94b022af74` · YouTube `6af7941962b70b94b022adba`. **Desde 31-dic: Facebook `6b367e2fff36e1dda25c3994` está en Buffer en lugar de YouTube (el id de YouTube ya no existe; YouTube va por YouTube Studio). Facebook publica como Reel el mismo video y texto de TikTok (ver ESTADO 31-dic).** Antes: Facebook fuera de Buffer (no había cupo); ver DECISIONES.md.

## Aviso del 29-dic-2026
- **Kit v6 (29-dic, manda sobre lo de abajo).** Medido en TikTok Studio (4x1000): queda 43 % en el segundo 2, 31 % en el 4, 18 % en el 8 y 8 % en el 18. Por eso:
  1. La portada dura **2,0 s** (antes 0,6) y la cifra “golpea”. `durationMs` esperado = suma de `dur` + **2000**.
  2. Pastilla “+ Síguenos: un video al día” desde la segunda escena (la pone el kit; se cambia con `"seguir"` en el spec). Nada propio del spec debe bajar de y 1440.
  3. Toda narración termina con “Síguenos, que mañana hay otra.” y su primera frase dice lo mismo que la portada.
  4. Buffer: subir el mp4 con `upload_asset` (URL pública) y usar el id en `create_post`; el archivo queda alojado en Buffer.
- **Temas (29-dic):** en TikTok, prioridad a reglas y cifras oficiales de Colombia que sirven a mayores de 45: pensión, arriendo, cesantías, salud, bancos, compras, impuestos, herencias. Los ejemplos inventados quedan como relleno.
- **Cada martes** la métrica principal es seguidores netos de la semana en TikTok (la da la tarea con navegador), y después guardados y compartidos.
- **Actualizado 29-dic, 5:00 p. m.:** YouTube se programa en YouTube Studio desde una sesión con navegador (gratis, sin límite visto con 11 subidas seguidas). La sesión de la nube no intenta YouTube en Buffer. Sigue produciendo el video genérico de cada día en `v/` y su título y texto de YouTube en `copys.json`, para que la sesión con navegador lo suba. No borrar de `v/` un genérico que todavía no esté en YouTube Studio. Lo de abajo queda como historial.
- **YouTube en pausa forzada:** Buffer dejó de aceptar publicación automática en YouTube con el plan gratis. Hasta que el dueño decida, el horizonte se cumple con TikTok e Instagram; en cada sesión, un solo intento de `create_post` en YouTube por si vuelve. Detalle en ESTADO.md.

## Cambios del 22-dic-2026 (mandan sobre lo que diga más abajo)
- **Portada v5 obligatoria:** `"portada": {"texto": "Tu tarjeta “gratis” te cuesta", "cifra": "$624", "abajo": "Trampa del banco #3"}`. La cifra es lo que la persona pierde, paga de más o gana. “$3,7 millones” se dibuja en dos pisos. Ejemplos en `produccion/2026-12-22-chat/`.
- **Arranque:** el kit ya muestra la primera escena armada al salir de la portada. No volver a dejar pantalla vacía.
- **TikTok: `thumbnailOffset` 300**, no 0. Instagram sigue en 0.
- **Voz en todos los videos de TikTok.** 7 p. m.: pares mujer, impares hombre. 12:00: al revés, para que cada día tenga las dos. La primera frase dice el problema, sin saludo.
- **TikTok siempre en pesos colombianos** (decisión del dueño, 22-dic): montos que una persona en Colombia reconoce, tasas por debajo de la usura vigente y “En pesos colombianos” en supuestos y texto. Instagram y YouTube, “$” genérico: el video de las 12:00 se renderiza dos veces, `v/AAAA-MM-DD.mp4` (genérico) y `v/AAAA-MM-DD-co.mp4` (TikTok, en pesos y con voz).
- Cifras oficiales (usura, tasas): solo con fuente y fecha en los supuestos y el texto.
- Audiencia real: Colombia 91 %, 71 % de 45 años o más. Letra grande, frases completas, temas de esa edad (CDT, pensión, préstamos, seguros, ayudar a los hijos).

## Cadencia (desde el 14-dic-2026, decidido por el dueño el 13-dic)
- **Sesión diaria**, 1:40 p. m. hora Bogotá (antes martes y viernes). Motivo: más intentos (cada video recibe una prueba de 150–300 vistas en TikTok; más videos = más oportunidades de que uno despegue) y el tope de Buffer gratis (10 en cola por canal) obliga a reponer a diario.
- **TikTok: 2 videos al día.** 12:00 p. m. = video del experimento en curso (lo mismo que va a Instagram y YouTube). **7:00 p. m. = serie de búsqueda** (solo TikTok): temas que la gente escribe en el buscador, con la frase de búsqueda como gancho en pantalla y al inicio del título. Ruta del mp4: `v/AAAA-MM-DD-pm.mp4`. Specs en `produccion/<carpeta>/spec_AAAA-MM-DD-pm.json`.
- **Voz en la serie de búsqueda (desde el 14-dic, aprobado por el dueño el 13-dic):** todo video de las 7:00 p. m. lleva narración. Días pares: voz de mujer (`ef_dora`); días impares: voz de hombre (`em_alex`). Flujo: render normal con `psh_v4.py` → `python3 kit/voz/narrar.py IN.mp4 spec.json OUT.mp4` (instala antes `pip install --break-system-packages kokoro-onnx soundfile` y `apt-get install -y espeak-ng`; los modelos se bajan solos de GitHub). El spec lleva `"narracion"` (guion de ~60 palabras en tono de conversación, que diga las mismas cifras de la pantalla, en una sola toma, sin “dólares” ni moneda: se dice el número) y `"voz"`. Si `narrar.py` falla dos veces, publica sin voz y anótalo en ESTADO.md. Ver `kit/voz/README.md`.
- Instagram y YouTube siguen con 1 al día (12:00 p. m.).
- **Horizonte**: Instagram y YouTube, hasta hoy + 7 días. TikTok, todo lo que quepa en 10: cada día publica 2 y se liberan 2 cupos; prioridad al video de las 12:00 (experimento) y luego a los de las 7:00 p. m. en orden de fecha. Si hay mp4 y textos ya producidos y pendientes (ver `copys.json` con estado “pendiente”), prográmalos antes de producir nuevos.
- Serie de búsqueda: un tema por día con alta intención de búsqueda (mora, compra de cartera, tasa efectiva anual, salir de deudas, fecha de corte, cuota de manejo, reportado en centrales de riesgo, CDT o plazo fijo, préstamo de libranza, leasing, crédito de vivienda, cesantías, prima, retiro de efectivo…). Regla de 21 días sin repetir también aplica. Formato y fondo distintos al video de las 12:00 del mismo día.
- Mensaje final: los días sin errores y que no son martes, una sola línea (“Programado hasta …, sin errores”). Martes: el informe completo.

## Sesión (diaria)
1. **Repo**: el repo ya está clonado en tu directorio de trabajo (si no lo ves, búscalo con `git rev-parse --show-toplevel` o `ls`). Configura `git config user.name "Plata Sin Humo"` y `git config user.email platasinhumo@gmail.com`. No uses `add_repo`. Si no encuentras el repo, avisa en 2 líneas y termina.
2. **Leer**: este manual, `ops/ESTADO.md`, `ops/EXPERIMENTOS.md`, `ops/TEMAS.md` y la última sección de `ops/METRICAS.md`.
3. **Verificar lo publicado**: `list_posts` (organización arriba) con `dueAt` desde la sesión anterior hasta ahora. Todo debe estar `sent`. Si hay `error`, lee el mensaje, corrige (URL caída → vuelve a subir el mp4; texto largo → acórtalo) y reprograma para hoy 7:00 p. m. sin duplicar. Anótalo en ESTADO.md.
4. **Medir (solo martes)**: `list_posts` con `status ["sent"]` e `includeMetrics: true` de los últimos 14 días; procesa con Python (no a mano). Solo cuentan posts con 72 h o más. Agrega a `ops/METRICAS.md` una sección con: vistas por canal (media, mediana, máx.), top 5 de TikTok con tema y gancho, guardados, compartidos y seguidores nuevos, y el resultado del experimento en curso. Decide el experimento siguiente según EXPERIMENTOS.md.
5. **Horizonte**: ver “Cadencia” (TikTok 2 al día; Instagram y YouTube hasta 7 días después de hoy), sin pasar de 10 publicaciones programadas por canal (cuenta las que ya hay con `list_posts status ["scheduled"]`). Es idempotente: si una fecha ya tiene post en un canal, no la vuelvas a programar en ese canal.
6. **Producir** cada día que falte (ver “Producción”).
7. **Subir los mp4** (ver “Alojamiento”) y comprobar con `curl -sI` que cada URL responde 200 antes de programar.
8. **Programar** en los 3 canales (ver “Publicación”).
9. **Cerrar**: actualiza ESTADO.md (horizonte, portada siguiente, registro de la sesión), TEMAS.md y, si cambió algo, EXPERIMENTOS.md. Commit y `git push origin main`. Termina con un mensaje de máximo 4 líneas: hasta qué día quedó programado, errores y cómo se resolvieron, y los martes la cifra clave de la semana y la decisión que tomaste.

Nunca escribas contraseñas, crees cuentas ni resuelvas captchas. No borres publicaciones ya publicadas. Puedes editar o borrar publicaciones **programadas por ti** si están mal (no se publicaron, es reversible).

## Mejora continua (regla del dueño, 1-dic-2026)
El objetivo es crecer hasta que el medio se monetice. Cada sesión deja el sistema un poco mejor que como lo encontró; no basta con publicar.
- **Cada martes**, con los datos (METRICAS.md): decide **un** cambio para la semana siguiente según EXPERIMENTOS.md. El ganador de cada experimento pasa a regla vigente; lo que pierde se retira y se anota por qué.
- **Métrica que manda:** compartidos + guardados por cada 1.000 vistas, y el % del video que se ve (averageTimeWatched ÷ duración). Las vistas solas no deciden nada.
- **Si dos semanas seguidas no mejora la métrica que manda**, el siguiente cambio debe ser más grande (formato, estructura o ángulo), no un ajuste pequeño.
- **Cuando se acabe el calendario de experimentos**, propón y agenda los siguientes 4 en EXPERIMENTOS.md a partir de lo aprendido. Nunca te quedes sin experimento en curso.
- **Lo que no se puede hacer automático y sin costo** (por ejemplo, música en tendencia) no se propone; ver DECISIONES.md.
- Cada martes, el mensaje final incluye: cifra clave, qué se aprendió, qué cambia y qué se espera ver.

## Producción
**Desde el 9-dic-2026 se usa el kit v4** (`kit/psh_v4.py`); v3 (`psh_render.py` + `make_video_v3.py`) queda solo como referencia. Motivo en DECISIONES.md (1-dic).
- Un video por día (TikTok, Reel y Short usan el mismo mp4). Proceso: spec JSON del día → `python3 kit/psh_v4.py kit/Archivo.ttf spec.json OUT/AAAA-MM-DD.mp4 SEED`. La fuente está en el repo. Specs de ejemplo listos y probados: `kit/ejemplos_v4/` (recibo y quiz). Trabaja en una carpeta fuera del repo (por ejemplo /tmp/psh) y copia al repo solo lo que se guarda.
- **Formatos (rotan día a día, nunca el mismo dos días seguidos):**
  - `recibo`: un recibo de papel que se imprime línea por línea con el costo escondido y un TOTAL que corre; sello naranja con la consecuencia. Escenas: recibo → compara → pasos → cta.
  - `quiz`: pregunta con dos opciones A/B que entran desde los lados y “Comenta A o B antes de ver la respuesta”; luego la respuesta con cifras que corren. Escenas: quiz → revela → pasos → cta. Es el formato que pide comentarios.
  - Si se agrega un formato nuevo, va como función `esc_*` en `psh_v4.py` y con un ejemplo en `kit/ejemplos_v4/`.
- **Fondos (rotan): verde #0F3D2E → crema #F2EEE6 → ink #121212.** El naranja #FF5B1F es acento (cifras, sello, opción, barra), no fondo. Así el feed deja de ser un bloque naranja. Archivo 600–900.
- **Portada (regla dura, 18-dic-2026):** el primer fotograma es la portada en las 3 redes. `psh_v4.py` antepone 0,6 s de portada (gancho grande y centrado, chip PLATA SIN HUMO, subtítulo = la pregunta del quiz o `portada.sub` del spec). Todo el texto va entre y 420 y 1500 porque la cuadrícula del perfil recorta a 3:4 (y 240–1680). Si el gancho no sirve como portada, pon `"portada": {"texto": "…", "sub": "…"}` en el spec. Revisa el fotograma 0 recortado a 3:4 antes de publicar. Motivo: el dueño vio el 18-dic portadas vacías o cortadas en el perfil de TikTok (el frame 0 tenía el recibo a medio entrar y el gancho arriba).
- **Movimiento desde el frame 0** (regla dura): algo tiene que estar entrando o corriendo en el primer segundo (el recibo sube, las opciones entran, las cifras cuentan). Nada de cuadros quietos al inicio.
- Duración: 4 escenas, ~20–23 s en total.
- **Toda cifra se calcula con código** (guarda el script de cálculo junto al spec) y se explica en la slide de supuestos. Moneda genérica “$”. Nada inventado. Aviso: “Contenido educativo, no es asesoría financiera personalizada.”
- El siguiente formato y fondo están en ESTADO.md.
- Revisa con la vista: saca con ffmpeg un fotograma a los 0,1 s y otro al final de cada escena, y míralos. Si un texto se corta, se sale, se monta sobre una cifra o queda en el tercio de abajo (la zona que tapa la interfaz de TikTok), corrige y vuelve a renderizar.
- **Legibilidad (regla dura, 27-nov):** cada escena debe poder leerse con calma. En el spec, `dur` de cada escena ≥ palabras de la escena ÷ 4 (sin contar los supuestos de la escena cta). Si no cabe, recorta el texto; nunca bajes `dur` por debajo de esa regla. Compruébalo con `python3 kit/legibilidad.py spec.json` (cuenta todo el texto visible, gancho incluido en recibo y quiz; debe decir OK en cada escena).
- Gancho (`hook`): máximo ~30 caracteres, visible desde el frame 0. Reglas de gancho y temas en EXPERIMENTOS.md.
- Guarda en `produccion/AAAA-MM-DD/` (o una carpeta por sesión): spec.json, calculo.py, copys.md. No guardes PNG en el repo.

## Alojamiento (carpeta v/)
- Ruta: `v/AAAA-MM-DD.mp4` (fecha de publicación). Videos v4 de ~0,8 MB (CRF 26).
- Para que el repo no crezca de más, en cada sesión borra con `git rm` los mp4 de `v/` cuya fecha sea anterior a hoy − 3 días (ya los copió cada red). Commit normal: **no** reescribas la historia ni uses `push -f`. Nunca borres un video de una fecha que todavía no se publicó.
- Haz `git push origin main`. Si el push a `main` es rechazado, sube la rama `claude/videos-AAAA-MM-DD`, **no programes nada** (las URL no existirían en main) y avisa en el mensaje final con el error exacto.
- Espera ~1 minuto después del push y verifica cada URL con `curl -sI` (200 y `content-length` igual al tamaño del mp4 local; los v4 pesan ~0,8 MB).

## Publicación (Buffer, `create_post`)
Comunes: `mode customScheduled`, `dueAt "AAAA-MM-DDT12:00:00-05:00"`, `schedulingType automatic`, `assets [{video:{url}}]`.
- TikTok: `metadata.tiktok {title (≤90 car.), isAiGenerated:false}`, `assets[0].video.metadata.thumbnailOffset 0`. Texto: gancho + 1 frase + pregunta para comentar + aviso educativo + 4–5 hashtags.
- Instagram: `metadata.instagram {type:"reel", shouldShareToFeed:true, isAiGenerated:false}`, `assets[0].video.metadata.thumbnailOffset 0` (la portada). Texto: 2–4 frases + llamado a compartir con alguien concreto + pregunta + aviso + 5 hashtags.
- YouTube: `metadata.youtube {type:"short", title (≤90), categoryId:"27", privacy:"public", madeForKids:false}`. Texto: resumen con cifras + supuestos + aviso + hashtags.
- **Títulos de búsqueda (13-dic-2026):** el título de TikTok y el de YouTube empiezan con la frase que la gente escribe en el buscador (“retiro de efectivo con tarjeta de crédito”, “cuenta de ahorros sin cuota de manejo”, “plan anual o mensual”), seguida de la cifra. Motivo: en TikTok el 6,5 % de las vistas llega por búsqueda y se concentra en un tema viejo que sigue sumando; un video encontrable sigue trayendo vistas después de su prueba inicial. El texto del post sigue abriendo con el gancho (no cambia la variable de E3) y menciona la frase de búsqueda en la segunda oración.
- Los gráficos hechos con código no se marcan como IA.
- Después de crear, confirma que cada post quedó `scheduled` y que Buffer leyó la duración del video (assets[0].video.durationMs coincide con la suma de `dur` del spec + 600 ms de portada).

## Hashtags base
#finanzaspersonales #educacionfinanciera #platasinhumo + 2 del tema (#tarjetadecredito, #deudas, #credito, #ahorro, #bancos, #prestamos, #inversion…).
