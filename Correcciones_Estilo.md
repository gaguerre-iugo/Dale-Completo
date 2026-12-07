# Correcciones de estilo — Cuaderno de juegos Dale

Comparación entre la planilla Textos cuaderno de juegos DALE para CE (xlsx) y el libro publicado, con todas las decisiones de revisión tomadas. **No se modificó ningún archivo del libro.**

## Cómo se armó

- **Índice**: columna Indice de la planilla contra el título actual en content/toc.json.
- **Consigna**: columna Consigna contra los textos de instrucción de cada página (los que tienen data-id y coinciden con la planilla).
- **Retroalimentación**: columna Textos de retroalimentación contra los mensajes que muestra cada actividad (extraídos en RETROALIMENTACION_ACTIVIDADES.md). Se limpian los símbolos ✓/✗ y se separan los condicionales del tipo [si …: …].
- **Generar audio (consigna)**: Sí solo si cambian palabras, letras o tildes. Si únicamente cambian puntos, comas o espacios, el audio sigue sirviendo.
- **Generar audio (retro)**: la retroalimentación del libro es solo texto, no tiene audio: no hay nada que regenerar. Queda en No en todas.
- En Texto anterior / Texto actual se muestran solo los mensajes que cambian. Un guion (—) significa que no hay cambios.

## Decisiones aplicadas

| Caso | Decisión |
|---|---|
| Actividad 11 (1.ª): la planilla decía “sonido /t/” para la letra V | Error de tipografía. Se mantiene el libro (/v/): la consigna no cambia. |
| Actividades 4 (1.ª) y 20 (2.ª): la planilla escribía “Tenes” | Se mantiene “Tenés”: la consigna no cambia. |
| Actividad 21 (1.ª): la planilla decía “imágenes” | Se mantiene “palabras”. Se acepta la frase agregada de la letra D, con “palabras”. |
| Actividad 5 (1.ª): retroalimentación copiada de la actividad 4 | Se deja la retroalimentación actual del libro. |
| Índices de la primera parte | Se aceptan los títulos de la planilla (incluidos los cambios de contenido acordados). |
| Índices de la segunda parte | Se mantienen los títulos actuales, salvo la actividad 24: pasa a “24. Cambiar palabras”. |
| Retroalimentación | Se aprueban los 54 cambios restantes. |
| Audio | Se aprueba regenerar las 9 consignas marcadas. |

## Resumen

| Cambio | Actividades |
|---|---:|
| Índice | 38 |
| Consigna | 12 |
| Audio de consigna a regenerar | 9 |
| Retroalimentación (según extracción del 20/11) | 54 |
| Audio de retroalimentación | 0 (no existe) |

## Retroalimentación: estado real

La columna Retroalimentación de la tabla se calculó contra RETROALIMENTACION_ACTIVIDADES.md, una extracción del 20/11. Las páginas se modificaron después y **ya contienen casi todos los textos de la planilla**. Al volver a extraer los mensajes actuales, las diferencias reales son muy pocas.

Aplicado:

| Actividad | Página | Corrección |
|---|---|---|
| 19 (1.ª) | pg026_sec002.html | “correctas” → “correctos” |
| 22 (1.ª) | pg029_sec001.html | “correctas” → “correctos” |
| 24 (1.ª) | pg031_sec001.html | “correctas” → “correctos” |
| 26 (1.ª) | pg033_sec001.html | “correctas” → “correctos” |
| 28 (2.ª) | pg076_sec001.html | “correctas” → “correctos” |
| 11 (1.ª) | pg017_sec002.html | “Vuelve a revisar.” → “Volvé a revisar.” |

Decisiones aplicadas:

- **Actividad 23 (2.ª)**: se mantiene “seis” (la planilla decía “cinco”).
- **Actividad 20 (2.ª)**: se agregó el aviso “Mirá las palabras. En unos segundos se darán vuelta.”, con una vista previa de 3 segundos al inicio de la actividad.
- **Actividades 25 (1.ª) y 18 (2.ª)**: se quitó “Encontraste una pareja.” del mensaje de éxito.
- **Actividades 15, 17 y 24 (2.ª)**: se reemplazó “¡Muy bien! Quedó …” por “Correcto.”.

## Estado

Todas las decisiones están tomadas. Falta ejecutar los cambios en el libro:

- 38 títulos de índice (anexo al final).
- 12 consignas.
- Retroalimentación: ajustes ya aplicados en el libro.
- 9 audios de consigna.

## Tabla de correcciones

| Actividad | Indice | Consigna | Texto anterior | Texto actual | Generar Audio consigna | Retroalimentacion | Texto anterior | Texto actual | Generar Audio Retro |
|---|---|---|---|---|---|---|---|---|---|
| 1 (1.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Las opciones incorrectas se desmarcaron; las correctas quedan marcadas. Probá otra vez.<br>[Informativo] Primero seleccioná la vocal {vocal pendiente} para comenzar. | [Informativo] Primero seleccioná la vocal {siguiente letra} para comenzar. | No |
| 2 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 3 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Correcto. Todas las imágenes de E e I están en el grupo indicado.<br>[Error] Todavía faltan ubicar imágenes. Llevás {aciertos} correctas de {ubicadas} ubicadas.<br>[Error] No del todo. Tenés {aciertos} de {ubicadas} imágenes en el grupo correcto. Probá de nuevo. | [Éxito] Correcto. Todas las imágenes están en el grupo correcto.<br>[Error] Todavía no. Lograste {aciertos} de {ubicadas} imágenes en el grupo correcto. Probá de nuevo.<br>[Error] Todavía falta ubicar algunas imágenes. Llevás {aciertos} de {ubicadas} correctamente ubicadas. | No |
| 4 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Muy bien. Las dos palabras empiezan con la misma letra.<br>[Error] No coinciden. Las tarjetas se darán vuelta otra vez. | [Éxito] Muy bien. Las dos palabras empiezan con el mismo sonido.<br>[Error] No comienzan con el mismo sonido. Las tarjetas se darán vuelta otra vez. | No |
| 5 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 6 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] ¡Muy bien! Encontraste las 3 parejas. Quedan 2 tarjetas trampa sin pareja.<br>[Error] Estas tarjetas no empiezan con el mismo sonido. Probá otra vez.<br>[Error] Todavía no están las 3 parejas completas. Seguí escuchando y probando.<br>[Informativo] Elegiste una tarjeta. Ahora buscá otra que empiece con el mismo sonido.<br>[Informativo] Se desmarcó la tarjeta. Elegí una tarjeta para empezar. | [Éxito] ¡Muy bien! Encontraste las 3 parejas.<br>[Error] Estas imágenes no empiezan con el mismo sonido. Probá otra vez.<br>[Error] Todavía no están las 3 parejas completas. Seguí escuchando y buscando.<br>[Informativo] Elegiste una imagen. Ahora buscá otra que empiece con el mismo sonido. | No |
| 7 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Correcto. Todas las imágenes están en la fila correcta indicada.<br>[Error] No del todo. Revisá las imágenes marcadas con ✗ y probá otra vez. | [Éxito] Correcto. Todas las imágenes están en la fila correcta.<br>[Error] Todavía no. Revisá las imágenes marcadas con ✗ y probá otra vez. | No |
| 8 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 9 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Correcto. Clasificaste bien las imágenes de M y N.<br>[Error] No está del todo bien. Revisá las imágenes en M y N y volvé a intentar. | [Éxito] Correcto. Clasificaste bien todas las imágenes.<br>[Error] No está del todo bien. Revisá las imágenes clasificadas y volvé a intentar. | No |
| 10 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] ¡Muy bien! Las dos imágenes empiezan con el mismo sonido. ✓<br>[Error] No empiezan con el mismo sonido. ✗ Se vuelven a dar vuelta.<br>[Informativo] Elegiste una tarjeta. Buscá otra que empiece con el mismo sonido. | [Éxito] ¡Muy bien! Las dos imágenes empiezan con el mismo sonido.<br>[Error] No empiezan con el mismo sonido.<br>[Informativo] Elegiste una imagen. Buscá otra que empiece con el mismo sonido. | No |
| 11 (1.ª) | Sí | No | — | — | No | Sí | [Error] Seleccioná las imágenes de la letra {letra actual} y probá otra vez.<br>[Informativo] Primero seleccioná la letra {nextLetter} para comenzar.<br>[Informativo] Vuelve a revisar. | [Error] Seleccioná las imágenes que comienzan con el sonido {sonido actual} y probá otra vez.<br>[Error] Volvé a revisar.<br>[Informativo] Primero seleccioná la letra {rounds[0].letter} para comenzar. | No |
| 12 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 13 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Correcto. Descubriste los tres sonidos diferentes.<br>[Error] No del todo. Revisá las imágenes marcadas con ✗ y volvé a intentar. | [Éxito] Correcto. Descubriste las tres imágenes diferentes.<br>[Error] Revisá las imágenes marcadas con ✗ y volvé a intentarlo. | No |
| 14 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 15 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 16 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 17 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 18 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 19 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Tenés {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] Revisá esta palabra | [Error] Todavía no. Tenés {aciertos} de {espacios} correctos. | No |
| 20 (1.ª) | Sí | Sí | Mirá las imágenes y seleccioná cada tarjeta para escuchar su nombre.<br><br>Intentá memorizarlas.<br><br>Cuando hayas seleccionado todas, las tarjetas se darán vuelta.<br><br>Escribí los nombres de cada una, usando el teclado.<br><br>Si te equivocas en una palabra, podés intentar otra vez. Si no recordás alguna, podés volver a tocar la tarjeta. | Mirá las imágenes y seleccioná cada tarjeta para escuchar su nombre.<br><br>Intentá memorizarlas.<br><br>Cuando hayas seleccionado todas, las tarjetas se darán vuelta.<br><br>Escribí los nombres de cada una, usando el teclado.<br><br>Si te equivocás en una palabra, podés intentar otra vez. Si no recordás alguna, podés volver a tocar la tarjeta. | Sí | Sí | [Éxito] Correcto<br>[Error] Todavía faltan palabras. Revisá las marcadas con ✗ y probá otra vez.<br>[Error] Intentá otra vez<br>[Informativo] Ahora escribí las palabras que recuerdes. Cada acierto descubre su imagen.<br>[Informativo] Escuchaste: {respuesta}.<br>[Informativo] Tocá cada tarjeta para escuchar su nombre. | [Error] Intentá otra vez.<br>[Error] Todavía faltan palabras.<br>[Error] Ahora escribí las palabras que recuerdes.<br>[Error] Tocá cada tarjeta para escuchar su nombre. | No |
| 21 (1.ª) | Sí | Sí | Mirá con atención las palabras. Al seleccionarlas, podés escuchar sus nombres.<br><br>Seleccioná la letra B, después seleccioná las palabras que comienzan con el sonido /b/. | Mirá con atención las palabras. Al seleccionarlas, podés escuchar sus nombres.<br><br>Seleccioná la letra B, después seleccioná las palabras que comienzan con el sonido /b/.<br><br>A continuación seleccioná la letra D, luego seleccioná las palabras que comienzan con el sonido /d/. | Sí | Sí | [Éxito] ¡Bien! Ahora seleccioná la letra D.<br>[Éxito] ¡Listo! Encontraste las palabras de B y D.<br>[Error] Revisá las palabras marcadas: no empiezan con {letra de la ronda}.<br>[Error] Todavía faltan palabras que empiezan con {letra de la ronda}.<br>[Informativo] Primero seleccioná la letra {nextLetter()} para comenzar. | [Éxito] ¡Bien! Ahora buscá las palabras que empiezan con el sonido /d/.<br>[Éxito] ¡Listo! Encontraste las palabras que empiezan con el sonido /b/ y el sonido /d/.<br>[Error] Revisá las palabras marcadas.<br>[Error] Todavía faltan palabras que empiezan con el sonido {sonido de la ronda}. | No |
| 22 (1.ª) | Sí | No | — | — | No | Sí | [Error] No del todo. Tenés {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] Revisá esta palabra | [Error] Todavía no. Tenés {aciertos} de {espacios} correctos. | No |
| 23 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 24 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Correcto. Escribiste todas las palabras.<br>[Error] No del todo. Tenés {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] Revisá esta palabra | [Éxito] Correcto. Escribiste todos los nombres.<br>[Error] Todavía no. Tenés {aciertos} de {espacios} correctos. | No |
| 25 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] ¡Muy bien! Encontraste una pareja. | [Éxito] ¡Muy bien! Uniste una definición con su imagen. | No |
| 26 (1.ª) | Sí | No | — | — | No | Sí | [Éxito] Correcto. Escribiste todas las palabras.<br>[Error] No del todo. Tenés {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] [si {vacio}: ✗ Escribe esta palabra<br>[Error] Revisá esta palabra | [Éxito] Correcto. Escribiste todos los nombres.<br>[Error] Todavía no. Tenés {aciertos} de {espacios} correctos. | No |
| 27 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 28 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 29 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 30 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 31 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 32 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 33 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 34 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 35 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 36 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 37 (1.ª) | Sí | No | — | — | No | No | — | — | No |
| 38 (1.ª) | Sí | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 1 (2.ª) | No | No | — | — | No | Sí | [Éxito] Correcto. Escribiste todas las palabras.<br>[Éxito] Lograste {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] [si {normalize(input.value) === ''}: ✗ Falta esta palabra<br>[Error] Revisá esta palabra | [Éxito] Correcto. Escribiste todos los nombres.<br>[Error] Todavía no. Tenés {aciertos} de {espacios} correctas. | No |
| 2 (2.ª) | No | No | — | — | No | Sí | [Error] Vuelve a revisar. | [Error] Volvé a revisar. | No |
| 3 (2.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez. | No |
| 4 (2.ª) | No | Sí | Mirá la imagen y las dos palabras.<br><br>Solo una de estas palabras representa lo que muestra la imagen.<br><br>Las palabras son muy parecidas, solo tienen un sonido diferente.<br><br>Compará las dos palabras ¿Qué sonido tienen diferente?<br><br>Seleccioná cuáles son las letras que cambian entre una y otra palabra, para que suenen diferente. | Mirá la imagen  y las dos palabras.<br><br>Solo una de estas palabras representa lo que muestra la imagen.<br><br>Las palabras son muy parecidas, solo tienen un sonido diferente.<br><br>Compará las dos palabras. ¿Qué sonido tienen diferente?<br><br>Seleccioná cuáles son las letras que cambian entre una y otra palabra para que suenen diferente.<br><br> | No | Sí | [Éxito] ¡Listo! Encontraste todas las diferencias.<br>[Éxito] ¡Muy bien! Encontraste la diferencia.<br>[Error] Esas letras no son las que cambian. Probá otra vez. | [Éxito] ¡Listo! Encontraste todos los sonidos diferentes.<br>[Éxito] ¡Muy bien! Encontraste el sonido diferente.<br>[Error] Ese no es el sonido que cambia. Probá otra vez. | No |
| 5 (2.ª) | No | No | — | — | No | No | — | — | No |
| 6 (2.ª) | No | Sí | Mirá con atención las imágenes. Al seleccionarlas, podés escuchar sus nombres.<br><br>Podés escucharlas varias veces porque deberás recordarlas.<br><br>Cuando hayas seleccionado todas las imágenes, se darán vuelta.<br><br>Escribí las palabras de las imágenes que recuerdes.<br><br>Si una palabra no es correcta, podés intentar otra vez. Si la has olvidado, puedes volver a dar vuelta la imagen al seleccionarla. | Mirá con atención las imágenes. Al seleccionarlas, podés escuchar sus nombres.<br><br>Podés escucharlas varias veces porque deberás recordarlas.<br><br>Cuando hayas seleccionado todas las imágenes, se darán vuelta.<br><br>Escribí las palabras de las imágenes que recuerdes.<br><br>Si una palabra no es correcta, podés intentar otra vez.<br><br>Si la has olvidado, podés volver a dar vuelta la imagen al seleccionarla. | Sí | Sí | [Éxito] Correcto<br>[Error] Revisá las marcadas con ✗ y probá otra vez.<br>[Error] Intentá otra vez<br>[Informativo] Ahora escribí las palabras que recuerdes. Cada acierto descubre su imagen.<br>[Informativo] Escuchaste: {respuesta}.<br>[Informativo] Tocá cada tarjeta para escuchar su nombre. | [Éxito] Correcto.<br>[Error] Intentá otra vez.<br>[Error] Ahora escribí las palabras que recuerdes.<br>[Error] Escuchaste {respuesta}.<br>[Error] Tocá cada tarjeta para escuchar su nombre. | No |
| 7 (2.ª) | No | Sí | Lee las palabras alargando sus sonidos. Al seleccionarlas, podés escucharlas.<br><br>Seleccioná las palabras que contengan el sonido /r/ suave.<br><br>Seguí buscando hasta encontrar todas las palabras que contienen el sonido /r/ suave. | Leé las palabras alargando sus sonidos. Al seleccionarlas, podés escucharlas.<br><br>Seleccioná las palabras que contengan el sonido /r/ suave.<br><br>Seguí buscando hasta encontrar todas las palabras que contienen el sonido /r/ suave. | Sí | Sí | [Éxito] ¡Listo! Encontraste las palabras con /r/ suave.<br>[Error] Todavía faltan palabras con /r/ suave. Seguí buscando. | [Éxito] ¡Listo! Encontraste las palabras con el sonido /r/ suave.<br>[Error] Todavía faltan palabras con el sonido /r/ suave. Seguí buscando. | No |
| 8 (2.ª) | No | No | — | — | No | Sí | [Éxito] ¡Muy bien! Encontraste una pareja.<br>[Error] Esa no es la imagen correcta. Volvé a intentarlo. | [Éxito] ¡Muy bien! Uniste una definición con su imagen.<br>[Error] Esa no es la imagen. Volvé a intentarlo. | No |
| 9 (2.ª) | No | Sí | Mirá la imagen y las dos palabras.<br><br>Solo una de estas palabras representa lo que muestra la imagen.<br><br>Las palabras son muy parecidas, solo tienen un sonido diferente.<br><br>Compará las dos palabras ¿Qué sonido tienen diferente?<br><br>Seleccioná cuáles son las letras que cambian entre una y otra palabra, para que suenen diferente. | Mirá la imagen  y las dos palabras.<br><br>Solo una de estas palabras representa lo que muestra la imagen.<br><br>Las palabras son muy parecidas, solo tienen un sonido diferente.<br><br>Compará las dos palabras. ¿Qué sonido tienen diferente?<br><br>Seleccioná cuáles son las letras que cambian entre una y otra palabra para que suenen diferente.<br><br> | No | Sí | [Éxito] ¡Listo! Encontraste todas las diferencias.<br>[Éxito] ¡Muy bien! Encontraste la diferencia.<br>[Error] Esas letras no son las que cambian. Probá otra vez. | [Éxito] ¡Listo! Encontraste todos los sonidos diferentes.<br>[Éxito] ¡Muy bien! Encontraste el sonido diferente.<br>[Error] Ese no es el sonido que cambia. Probá otra vez. | No |
| 10 (2.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez.<br>[Error] Todavía faltan palabras por ordenar. | No |
| 11 (2.ª) | No | Sí | Mirá atentamente las imágenes. Seleccionalas y escucha sus nombres.<br><br>Seleccioná las palabras que contengan el sonido /s/.<br><br>Seguí buscando hasta encontrar todas las palabras que contienen el sonido /s/. | Mirá atentamente las imágenes. Seleccionalas y escuchá sus nombres.<br><br>Seleccioná las palabras que contengan el sonido /s/.<br><br>Seguí buscando hasta encontrar todas las palabras que contienen el sonido /s/. | Sí | Sí | [Éxito] ¡Muy bien! Encontraste todas las palabras.<br>[Error] Revisá las palabras en rojo.<br>[Error] Seguí buscando: todavía faltan palabras. | [Éxito] Correcto. Encontraste todas las imágenes.<br>[Error] Todavía no. Revisá las imágenes en rojo y volvé a intentar.<br>[Error] Seguí buscando: todavía faltan imágenes. | No |
| 12 (2.ª) | No | No | — | — | No | Sí | [Éxito] ¡Muy bien! Formaste una pareja. | [Éxito] ¡Muy bien! Formaste una pareja con el mismo sonido inicial. | No |
| 13 (2.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez.<br>[Error] Todavía faltan palabras por ordenar. | No |
| 14 (2.ª) | No | No | — | — | No | Sí | [Éxito] ¡Listo! Formaste todas las palabras nuevas.<br>[Éxito] ¡Muy bien! Quedó {palabra resultante}.<br>[Error] Ese no es el último sonido. Probá otra vez.<br>[Error] Todavía faltan palabras por cambiar. | — | No |
| 15 (2.ª) | No | Sí | Seleccioná cada una de las palabras y escuchalas, prestando mucha atención a su sonido final.<br><br>Escribí en los espacios cómo quedaría cada una de las palabras si se le saca su sonido final. | Seleccioná cada una de las palabras y escuchalas, prestando mucha atención a su sonido final.<br>Escribí en los espacios cómo quedaría cada una de las palabras si se le sacara su sonido final. | Sí | Sí | [Éxito] ¡Muy bien! Quedó {card.dataset.answer}. | [Éxito] Correcto.<br>[Error] Revisá la palabra.<br>[Error] Todavía faltan palabras por cambiar. | No |
| 16 (2.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez.<br>[Error] Todavía faltan palabras por ordenar. | No |
| 17 (2.ª) | No | Sí | Seleccioná cada una de las palabras y escuchalas, prestando mucha atención a su sonido final.<br><br>Escribí en los espacios cómo quedaría cada una de las palabras si se le saca su sonido final. | Seleccioná cada una de las palabras y escuchalas, prestando mucha atención a su sonido final.<br>Escribí en los espacios cómo quedaría cada una de las palabras si se le sacara su sonido final. | Sí | Sí | [Éxito] ¡Muy bien! Quedó {card.dataset.answer}. | [Éxito] Correcto.<br>[Error] Revisá la palabra.<br>[Error] Todavía faltan palabras por cambiar. | No |
| 18 (2.ª) | No | No | — | — | No | Sí | [Éxito] ¡Muy bien! Encontraste una pareja. | [Éxito] ¡Muy bien! Uniste una definición con su imagen.<br>[Error] Todavía faltan parejas por unir. | No |
| 19 (2.ª) | No | No | — | — | No | Sí | [Éxito] Correcto. Escribiste todas las palabras.<br>[Éxito] Tenés {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] [si {normalize(input.value) === ''}: ✗ Falta esta palabra<br>[Error] Revisá esta palabra | [Éxito] Correcto. Escribiste todos los nombres.<br>[Error] Tenés {aciertos} de {espacios} correctas. | No |
| 20 (2.ª) | No | No | — | — | No | Sí | [Informativo] Tocá una tarjeta para dar vuelta y escuchar la palabra. | [Informativo] Ahora buscá las parejas. Tocá dos tarjetas por turno.<br>[Informativo] Mirá las palabras. En unos segundos se darán vuelta. | No |
| 21 (2.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez.<br>[Error] Todavía faltan palabras por ordenar. | No |
| 22 (2.ª) | No | No | — | — | No | Sí | [Éxito] ¡Muy bien! Ahora buscá el sonido /{siguiente}/.<br>[Éxito] ¡Listo! Encontraste las palabras de los tres sonidos.<br>[Error] Esas palabras no contienen el sonido /{sonido objetivo}/. Revisá las marcadas. | [Éxito] ¡Muy bien! Ahora buscá las palabras con el sonido /{siguiente}/.<br>[Éxito] ¡Listo! Encontraste todas las palabras.<br>[Error] Esas palabras no contienen el sonido /{sonido objetivo}/. Revisá las marcadas en rojo. | No |
| 23 (2.ª) | No | Sí | Mirá las imágenes y seleccioná cada tarjeta para escuchar su nombre.<br><br>Intentá memorizarlas.<br><br>Cuando hayas seleccionado todas, las tarjetas se darán vuelta.<br><br>Escribí los nombres de cada una, usando el teclado.<br><br>Si te equivocas en una palabra, podés intentar otra vez. Si no recordás alguna, podés volver a tocar la tarjeta. | Mirá las imágenes y seleccioná cada tarjeta para escuchar su nombre.<br><br>Intentá memorizarlas.<br><br>Cuando hayas seleccionado todas, las tarjetas se darán vuelta.<br><br>Escribí los nombres de cada una, usando el teclado.<br><br>Si te equivocás en una palabra, podés intentar otra vez. Si no recordás alguna, podés volver a tocar la tarjeta. | Sí | Sí | [Éxito] ¡Correcto! Recordaste las seis palabras.<br>[Éxito] Correcto<br>[Error] Revisá las marcadas con ✗ y probá otra vez.<br>[Error] Intentá otra vez<br>[Informativo] Ahora escribí las palabras que recuerdes. Cada acierto descubre su imagen.<br>[Informativo] Escuchaste: {respuesta}.<br>[Informativo] Tocá cada tarjeta para escuchar su nombre. | [Éxito] ¡Correcto! Recordaste las cinco palabras.<br>[Éxito] Correcto.<br>[Error] Intentá otra vez.<br>[Error] Ahora escribí las palabras que recuerdes.<br>[Error] Escuchaste {respuesta}.<br>[Error] Tocá cada tarjeta para escuchar su nombre. | No |
| 24 (2.ª) | Sí | Sí | Seleccioná cada una de las palabras y escuchalas, prestando mucha atención a su sonido final.<br><br>Escribí en los espacios cómo quedaría cada una de las palabras si se le saca su sonido final. | Seleccioná cada una de las palabras y escuchalas, prestando mucha atención a su sonido final.<br>Escribí en los espacios cómo quedaría cada una de las palabras si se le sacara su sonido final. | Sí | Sí | [Éxito] ¡Muy bien! Quedó {card.dataset.answer}.<br>[Éxito] ¡Listo! Encontraste las palabras con el sonido /k/.<br>[Error] Revisá las palabras marcadas: no tienen el sonido /k/.<br>[Error] Todavía faltan palabras con el sonido /k/. | [Éxito] Correcto.<br>[Error] Revisá la palabra. | No |
| 25 (2.ª) | No | No | — | — | No | Sí | [Éxito] ¡Listo! Formaste todas las palabras nuevas.<br>[Éxito] ¡Muy bien! Quedó {palabra resultante}.<br>[Error] Ese no es el último sonido. Probá otra vez.<br>[Error] Revisá las palabras marcadas: no tienen el sonido /c/.<br>[Error] Todavía faltan palabras por cambiar. | [Error] Revisá las palabras marcadas en rojo: no tienen el sonido /c/. | No |
| 26 (2.ª) | No | No | — | — | No | Sí | [Error] Todavía no. Fijate el orden de las letras y probá otra vez. | [Error] Todavía no. Fijate en el orden de las letras y probá otra vez.<br>[Error] Todavía faltan palabras por ordenar. | No |
| 27 (2.ª) | No | Sí | Mirá la imagen y las dos palabras.<br><br>Solo una de estas palabras representa lo que muestra la imagen.<br><br>Las palabras son muy parecidas, solo tienen un sonido diferente.<br><br>Compará las dos palabras ¿Qué sonido tienen diferente?<br><br>Seleccioná cuáles son las letras que cambian entre una y otra palabra, para que suenen diferente. | Mirá la imagen  y las dos palabras.<br><br>Solo una de estas palabras representa lo que muestra la imagen.<br><br>Las palabras son muy parecidas, solo tienen un sonido diferente.<br><br>Compará las dos palabras. ¿Qué sonido tienen diferente?<br><br>Seleccioná cuáles son las letras que cambian entre una y otra palabra para que suenen diferente.<br><br> | No | Sí | — | [Error] Todavía faltan diferencias por encontrar. | No |
| 28 (2.ª) | No | No | — | — | No | Sí | [Éxito] Correcto. Escribiste todas las palabras.<br>[Éxito] Tenés {aciertos} de {espacios} correctas.<br>[Error] Correcto<br>[Error] [si {normalize(input.value) === ''}: ✗ Falta esta palabra<br>[Error] Revisá esta palabra | [Éxito] Correcto. Escribiste todos los nombres.<br>[Error] Todavía no. Tenés {aciertos} de {espacios} correctos. | No |

## Anexo: cambios de índice

| Actividad | Índice actual | Índice propuesto |
|---|---|---|
| 2 (1.ª) | 2 Vocales O y U: Armar parejas | 2. Vocales O U. Armar parejas. |
| 3 (1.ª) | 3 Vocales: ¿Dónde va la imagen? | 3. Vocales. ¿Dónde va la imagen? |
| 4 (1.ª) | 4 Vocales: Memory de sonido inicial | 4. Vocales. Juego de la memoria. |
| 5 (1.ª) | 5 M: ¿Cuáles son? | 5. ¿Cuáles son? |
| 6 (1.ª) | 6 S: Armar parejas | 6. S. Armar parejas. |
| 7 (1.ª) | 7 R: ¿En qué fila van? | 7. R. ¿En qué fila van? |
| 8 (1.ª) | 8 M y N: ¿Qué voy a decir? | 8. M y N. ¿Qué voy a decir? |
| 9 (1.ª) | 9 M y N: ¿Dónde va la imagen? | 9. M y N. ¿Dónde va la imagen? |
| 10 (1.ª) | 10 J: Memory | 10. J. Juego de la memoria. |
| 11 (1.ª) | 11 F: ¿Qué voy a decir? | 11. F. ¿Qué voy a decir? |
| 12 (1.ª) | 12 P: Agrupar | 12. P y F. Agrupar. |
| 13 (1.ª) | 13 T: El entrometido | 13. T. El entrometido. |
| 14 (1.ª) | 14 P y T: ¿Cuál es el sonido inicial? | 14. P y T. ¿Cuál es el sonido inicial? |
| 15 (1.ª) | 15 D: ¿Cuáles son? | 15. D. ¿Cuáles son? |
| 16 (1.ª) | 16 B: Detective de sonidos | 16. B. Detective de sonidos. |
| 17 (1.ª) | 17 G: Armar parejas | 17. G. Armar parejas. |
| 18 (1.ª) | 18 L y N: Ordenar letras | 18. L y N. Ordenar letras. |
| 19 (1.ª) | 19 P y T: ¿Qué voy a escribir? | 19. P y T. ¿Qué voy a escribir? |
| 20 (1.ª) | 20 F y S: ¿Cuántas recordás? | 20. F y S. ¿Cuántas recordás? |
| 21 (1.ª) | 21 Detective de sonidos | 21. B y D. Detective de sonidos. |
| 22 (1.ª) | 22 B: ¿Qué voy a escribir? | 22. B y P. ¿Qué voy a escribir? |
| 23 (1.ª) | 23 M y N: Ordenar letras | 23. M y N. Ordenar letras. |
| 24 (1.ª) | 24 C y G: ¿Qué voy a escribir? | 24. C y G. ¿Qué voy a escribir? |
| 25 (1.ª) | 25 G: Definiciones | 25. G y C. Definiciones. |
| 26 (1.ª) | 26 G: ¿Qué voy a escribir? | 26. J y G. ¿Qué voy a escribir? |
| 27 (1.ª) | 27 CH y H: Ordenar letras | 27. CH y H. Ordenar letras. |
| 28 (1.ª) | 28 N y Ñ: Ordenar letras | 28. N y Ñ. Ordenar letras. |
| 29 (1.ª) | 29 Palabras dictadas | 29. Palabras dictadas. |
| 30 (1.ª) | 30 Palabras dictadas | 30. Palabras dictadas. |
| 31 (1.ª) | 31 Cambiar palabras | 31. Cambiar palabras. |
| 32 (1.ª) | 32 Palabras dictadas | 32. Palabras dictadas. |
| 33 (1.ª) | 33 Palabras dictadas | 33. Palabras dictadas. |
| 34 (1.ª) | 34 Cambiar palabras | 34. Cambiar palabras. |
| 35 (1.ª) | 35 LL y Y: Palabras dictadas | 35. Palabras dictadas. |
| 36 (1.ª) | 36 Palabras dictadas | 36. Palabras dictadas. |
| 37 (1.ª) | 37 Cambiar palabras | 37. Cambiar palabras. |
| 38 (1.ª) | 38 Z: Palabras dictadas | 38. Palabras dictadas. |
| 24 (2.ª) | 24 Cambiar palabras | 24. Cambiar palabras |
