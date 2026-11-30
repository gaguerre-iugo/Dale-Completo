# Auditoría de audios — 30/11/2026

Revisión sistemática de los 4.007 archivos de audio del libro (3.170 IDs por voz, con archivos compartidos entre actividades) para encontrar clips que suenan distinto del texto o que difieren entre Lucía y Mateo.

## Qué se revisó

| Chequeo | Cobertura | Resultado |
|---|---|---|
| Texto esperado vs. transcripción automática | 3.614 clips de hasta 6,5 s | 4 consignas con texto viejo (corregidas) |
| Ídem en clips largos | 393 clips de más de 6,5 s | sin errores nuevos |
| Una voz coincide con el texto y la otra no | 1.700 IDs presentes en ambas voces | 9 candidatos para escuchar |
| Duración y ritmo entre voces | 6.340 filas | 3 diferencias grandes, revisadas |
| Silencios iniciales y finales | 6.340 filas | 11 clips con ~1 s de espera |
| Voz que no corresponde | 4.007 archivos | 231 IDs sin grabación propia |
| Integridad del catálogo | 3.170 IDs por voz | 0 archivos faltantes |

## Corregido

| ID | Voz | Problema | Estado |
|---|---|---|---|
| pg038_im011 | Mateo | Leía solo la introducción y omitía las 20 letras de la imagen | Regenerado completo |
| pg066_n0010 | Lucía | Audio con el texto anterior (“Leé la palabra y fíjate…”) | Regenerado con el texto actual |
| pg066_n0012 | Lucía | Audio con el texto anterior (“Tocá la última letra…”) | Regenerado con el texto actual |
| pg073_n0009 | Lucía | Ídem pg066_n0010 | Regenerado |
| pg073_n0011 | Lucía | Ídem pg066_n0012 | Regenerado |

Las cuatro consignas de Lucía decían una frase que ya no está en pantalla. Mateo ya tenía la versión correcta.

## Mateo: 95 de 150 clips recuperados

231 IDs no tenían grabación propia y caían al archivo compartido, que es la voz de Lucía. De esos:

- **139** son textos de lectura fácil, **91** respuestas de actividades y **1** texto de página.
- **150** tienen texto real; **81** son marcadores (true, false, none, item-1,item-2…).
- Se generaron **95** en la voz de Mateo. Quedan **55** para mañana: el modelo gemini-3.8-flash-lite-tts tiene un límite de 100 pedidos por día.

Mientras tanto, esos 55 siguen sonando con la grabación compartida de Lucía.

## Candidatos para escuchar

De los 9 que marcó la comparación automática, se confirmaron de oído 7 que suenan bien: chivo, gasa, hilo, nube, dedo, barri y bebé. Eran falsos positivos de la transcripción sobre palabras sueltas.

Corregidos:

| ID | Página | Voz | Problema | Estado |
|---|---|---|---|---|
| pg010_word_mago | 10 | Mateo | Decía “mogo” | Reemplazado por la toma correcta de pg013_word_mago |
| pg042_sec001_activity_b69f5195b8c707c795932195 | 42 | Mateo | Decía “llama” sin sheísmo | Recortado de la lista de pg042_n0015, donde dice “shama” |

Con esto no queda ningún candidato abierto: los 9 se resolvieron.

## Sin problemas

- Ningún archivo falta ni está vacío.
- Ningún clip quedó en silencio: los 10 que la transcripción no reconoció tienen voz y volumen normales.
- Los clips de números y letras sueltos se transcriben mal por falta de contexto, pero suenan bien.
- pg044_im011 (Lucía, descripción truncada) no se usa en ninguna página: es un archivo huérfano.
