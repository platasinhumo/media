# Decisiones · Plata Sin Humo

## 29-dic-2026 · Prioridad: seguidores (dueño: “crecer en audiencia, que es el plan, y seguidores”)
Hallazgo: ningún video pedía seguir la cuenta, y el llamado final lo veía cerca del 8 %. Se cambió el kit (v6), la descripción del perfil de TikTok (“Lo que te cobran y lo que te deben en Colombia. Sin gurús. Un video cada día.”; antes “Lo que te cobran de más y cómo dejar de pagarlo. Sin gurús, con números.”) y la prioridad de temas. Fijar videos en el perfil no se puede desde la web: solo en la app (paso del dueño: arriendo 2027, 4x1000 y embargo de la pensión).

## 29-dic-2026 · YouTube directo en YouTube Studio
Buffer retiró la publicación automática de YouTube del plan gratis. Elegido: programar por tandas en YouTube Studio con el navegador del proyecto (gratis, oficial). Costo: necesita el Mac encendido una vez por semana. Descartados: “Notify Me” (exige publicar a mano) y plan pago de Buffer (regla de no pagar antes de tener tracción). Punto de revisión: 5-ene.

## 22-dic-2026, 10:10 a. m. · TikTok en pesos colombianos; cuenta en dólares como fase 2 (decidido por el dueño)
- **Todo TikTok va en pesos colombianos** desde hoy 12:00, con cifras a escala real y “En pesos colombianos” en supuestos y texto. Reemplaza la regla de moneda genérica “$” solo en TikTok. Instagram y YouTube siguen con “$” genérico.
- **Meta de fondo: vender un producto en dólares.** Esta cuenta es el laboratorio de formatos. El público en dólares (hispanos en Estados Unidos) va en una **cuenta nueva**, con cifras y temas de allá, porque un público ya formado no se muda cambiando la moneda del texto.
- **Condición para abrir la fase 2: 3 videos con más de 1.000 vistas y al menos 5 compartidos cada uno.** Umbral propuesto por Claude y aceptado por el dueño; se revisa el 5-ene-2027. Antes de eso no se crea ninguna cuenta, y crearla siempre lo hace el dueño.
- TikTok no paga por vistas en Colombia (su programa cubre ocho países, sin Colombia; consultado el 22-dic): el ingreso vendrá de producto propio, afiliados o marcas.

## 22-dic-2026 · Portada v5, arranque sin vacío, voz a las 12:00 y prueba en pesos
- **Portada v5** (`portada.cifra` en el spec): texto corto + cifra gigante sobre un tiquete de papel + remate. La anterior era legible, pero era una frase sobre color plano: no mostraba cuánto le cuesta a la persona.
- **Portadas que TikTok ignoró:** el 20-dic 12:00 y el 21-dic 7 p. m. salieron con un cuadro intermedio aunque iban con `thumbnailOffset 0`. Hipótesis: TikTok trata 0 como “sin elegir”. Desde hoy se usa **300** en TikTok. Verificado a las 12:30 con el video de las 12:00: TikTok Studio guarda la portada correcta (+$40.000), pero el perfil web muestra las opciones A/B, al parecer porque reproduce una vista previa animada. Por eso no es seguro que las del 20 y 21-dic estuvieran mal guardadas: mirar la portada en TikTok Studio, no en el perfil web. Confirmado por el dueño en el celular (22-dic, 3:24 p. m.): la app muestra +$40.000. `thumbnailOffset` 300 queda como regla.
- **Corrección a lo dicho el 18-dic:** las portadas publicadas sí se pueden cambiar, en TikTok Studio (Publicaciones › lápiz › Editar la portada), una vez al día y durante unos 5 días en la práctica (Studio dice 7; las del 15 y 16-dic 12:00 ya estaban bloqueadas). Solo con navegador, no por API. Corregidas hoy: 16-pm, 17, 17-pm, 20 y 21-pm.
- **E6, cifras a escala de pesos colombianos:** nació como prueba en parte de los videos; el mismo día el dueño la pasó a todo TikTok (ver arriba).
- Instagram y YouTube no se tocaron: siguen con los videos `-c` y los originales, con cifras genéricas.

## 13-dic-2026 · Más volumen, búsqueda y voz
Datos (TikTok Studio, 13-dic): 33 seguidores, 0 compartidos en 7 semanas, ~2 s vistos por video, 6,5 % del tráfico por búsqueda (concentrado en un tema viejo que sigue sumando). Tres semanas sin mejorar la métrica que manda.
Decidido por el dueño: (1) sesión diaria y 2 videos al día en TikTok; (2) serie de búsqueda a las 7:00 p. m.; (3) adelantar la prueba de voz narrada (sin esperar al 5-ene); (4) compartir los Reels de Instagram en la página de Facebook, si Meta lo permite sin pasos manuales.
Descartado: plan pago de Buffer (para 2 al día basta con reponer a diario; si la cola de 10 se queda corta, se revisa).
Resultado del mismo día:
- **Instagram → Facebook: descartado.** En el Centro de cuentas de Meta, “Compartir entre perfiles” solo comparte hacia perfiles personales de Facebook, no hacia la página de Plata Sin Humo; activarlo publicaría el contenido en un perfil personal (rompe la regla de independencia). No se tocó nada. Facebook sigue fuera hasta el 5-ene.
- **Voz narrada: bloqueada por red.** La opción gratis que corre en la nube es Piper (voces abiertas en español). Sus voces buenas se descargan de huggingface.co, que la red de la sesión bloquea; la única voz alcanzable por GitHub (v0.0.2, es-mls low) sale lenta y entrecortada: no sirve. Falta que el dueño permita huggingface.co en la configuración de Claude (Settings › Capabilities). Cuando se pueda: bajar una voz es_MX de calidad media o alta, guardarla en `kit/voz/` (para que la sesión programada no dependa de la red), agregar narración opcional a `psh_v4.py` (música más baja bajo la voz) y hacer un video de prueba para que el dueño lo vea antes de publicar.
- **Tarea programada diaria: hecha.** Se cambió desde el navegador (horario diario 1:40 p. m. e instrucciones de sesión diaria); primera corrida diaria el 14-dic.

## 1-dic-2026 · Música en tendencia: no, por ahora
El dueño pidió música en tendencia sin voz. Verificado: Buffer no puede poner sonidos en tendencia de TikTok al publicar solo (solo por notificación, terminando a mano en la app), y el conector de Buffer que usa la nube no tiene campo de audio para Instagram. Meter una canción con derechos dentro del mp4 arriesga que la silencien y no cuenta como sonido en tendencia. Las APIs de terceros con la biblioteca comercial de TikTok son de pago y probablemente no se alcanzan desde la nube (no verificado). Decisión del dueño: **seguir 100 % automático con la música generada del kit**. No volver a proponerlo salvo que aparezca una forma automática y sin costo.

## 1-dic-2026 · Kit v4: movimiento, formatos y colores nuevos
Pedido del dueño: el feed se ve todo naranja y blanco; variar y probar otro tipo de contenido. Datos: la gente mira 1–3 s y se va; el primer cuadro de v3 era un slide quieto; los videos de 31,7 s muestran una caída temprana de vistas (ver la nota del 1-dic en METRICAS.md).
Elegido: `kit/psh_v4.py`, con dos formatos que se ven distintos en el feed (recibo de papel que se imprime y quiz A/B que pide comentar), movimiento desde el frame 0, fondos verde/crema/ink con el naranja como acento, ~21 s en 4 escenas con la misma regla de lectura (≤4 palabras por segundo). Arranca el 9-dic; se mide como E2 (EXPERIMENTOS.md). Sin costo y sin tiempo del dueño.
Descartadas por ahora: voz sintética (sumar audio narrado cambia dos variables a la vez; queda para después de E2) y caras o avatares (más riesgo de que se vea falso; se revisa en el punto de decisión del 5-ene).

## 27-nov-2026 · Un solo repo público, conectado a la tarea
Problema: la primera sesión en la nube (27-nov) no produjo nada. La tarea programada no traía repos conectados y debía agregarlos con `add_repo` en plena ejecución; eso no está permitido en una ejecución programada. El repo público de videos se pudo clonar; el privado de operación no.

Verificado el 27-nov:
- Una tarea programada de Claude Code admite **un** repositorio conectado, que se clona al empezar cada ejecución, y puede hacer push a la rama que diga el prompt.
- En la pantalla de creación aparecen disponibles `platasinhumo/operacion` y `platasinhumo/media`.

Elegido (lo decidió el dueño): mover manual, kit, estado y specs al repo público `platasinhumo/media`, sin nombres ni datos personales, y conectar solo ese repo a una tarea nueva de Claude Code (martes y viernes 1:40 p. m.). La tarea vieja quedó desactivada; el repo privado `operacion` queda como archivo.

Descartadas:
- Mantener la operación privada: los videos necesitan una URL pública que Buffer pueda descargar y, desde la nube, el único alojamiento al que se llega es GitHub.
- Hacer las sesiones a mano en un chat: funciona, pero depende del dueño cada semana.

Supuesto, no verificado aún: que el push a `main` desde la tarea programada funcione sin bloqueo. Si falla, el manual indica subir una rama y avisar.

## 27-nov-2026 · Videos de 31,7 s
Los videos de 17 s (8 slides de 1,6 a 2,6 s) no se alcanzaban a leer. Se pasó a 3,2–4,5 s por slide (31,7 s en total) con máximo ~18 palabras por slide. Se rehicieron los del 28 al 30-nov.

## 24-nov-2026 · Operación 100 % en la nube con GitHub + Buffer
Problema: las sesiones dependían de un computador y un navegador (Metricool, TikTok Studio, Business Suite y luego subir videos a Drive). Tres sesiones seguidas fallaron por eso (6, 10 y 13-nov).

Elegido entonces: kit y estado en un repo privado, videos en `platasinhumo/media` (público) y publicación con el conector Buffer (reemplazado el 27-nov por un solo repo, ver arriba).

Verificado el 24-nov:
- La API de Buffer no recibe archivos: necesita una URL pública y estable hasta que se publique. La ayuda de Buffer dice que Drive no sirve (funcionó del 13 al 24-nov, pero fuera de lo soportado).
- Buffer aceptó un mp4 servido desde raw.githubusercontent.com (leyó duración y códec).
- Desde la nube hay salida a GitHub; Cloudinary, Facebook Graph y otros alojamientos están bloqueados.
- Plan gratis de Buffer: 3 canales y 10 publicaciones programadas por canal a la vez, sin límite mensual.

Descartadas:
- Drive: el único conector de Drive disponible no es de este proyecto (prohibido usarlo) y Buffer no lo soporta oficialmente.
- Cloudinary (gratis, recomendado por Buffer): desde la nube no se puede llegar a su API y exige guardar una clave secreta.
- Metricool: 20 publicaciones/mes en el plan gratis y requería navegador.
- Plan pago de Buffer (desde US$5–6 por canal al mes): no hace falta hoy; el límite de 10 alcanza con sesiones martes/viernes.
- API oficial de TikTok directa: las apps sin auditoría solo publican en privado.

Supuesto, no verificado aún: que Buffer descargue el video de GitHub en el momento de publicar igual que lo leyó al crear el post. Se confirma con las publicaciones del 28-nov en adelante.

## 24-nov-2026 · Facebook
Fuera por ahora. Buffer no tiene cupo (3 canales) e Instagram, que usa la misma distribución de Meta, saca 8 vistas por Reel vía API. Agregarlo costaría un paso manual del dueño para un canal que hoy no distribuye. Se revisa en el punto de decisión del 5-ene-2027.

## 24-nov-2026 · Contenido
Los datos de un mes (METRICAS.md) muestran que el problema no es publicar sino que nadie comparte ni guarda. Se pasa a experimentos semanales de una variable (EXPERIMENTOS.md) con punto de decisión el 5-ene-2027.
