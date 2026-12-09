# Guion hablado: aproximadamente cinco minutos

Título común: **IPv8 frente a IPv4 e IPv6: direcciones y demo en Python**.

Guion vinculado a las 14 diapositivas originales. El PPTX describe `-02`; las intervenciones siguientes lo identifican y actualizan. Usa `ACTUALIZACION_DIAPOSITIVAS.md` para preparar la pantalla. Las indicaciones entre corchetes no se leen. Autor confirmado por el usuario: Nicolas Riquelme Lozano. Los tiempos son de ensayo; incluye las pausas de terminal y ajusta a tu ritmo, sin acelerar para leerlo literalmente.

## 0:00–0:15 · Diapositiva 1 · Portada

[Muestra el título común.]

Hola, soy Nicolas Riquelme Lozano.

Hoy voy a comparar IPv8 con IPv4 e IPv6 y a mostrar una pequeña demo en Python. La pregunta es sencilla: ¿qué cambia en las direcciones y qué podemos comprobar realmente con un programa?

## 0:15–0:35 · Diapositiva 2 · Estado real

Antes de empezar, una aclaración: IPv4 e IPv6 son estándares. IPv8 es una propuesta individual. He revisado el registro de IETF el nueve de diciembre de 2026: la revisión actual es la cero tres. Esta presentación parte de la cero dos, así que señalaré las diferencias.

## 0:35–0:55 · Diapositiva 3 · Direccionamiento

Aquí vemos tamaños distintos: treinta y dos bits en IPv4, ciento veintiocho en IPv6 y sesenta y cuatro en esta propuesta IPv8. El ejemplo largo de la pantalla corresponde al borrador anterior. En la revisión nueva, el ejemplo se escribe separando los dos campos con un guion.

## 0:55–1:10 · Diapositiva 4 · IPv4

IPv4 resulta familiar por sus cuatro números. Su espacio es limitado y NAT permite compartir direcciones públicas, aunque añade trabajo a la gestión de conexiones. Para organizar redes se utiliza CIDR, como barra veinticuatro; las clases tradicionales son historia.

## 1:10–1:25 · Diapositiva 5 · IPv6

IPv6 amplía mucho ese espacio. También cambia el descubrimiento local: utiliza Neighbor Discovery sobre ICMPv6, en lugar de ARP. La coexistencia con IPv4 requiere planificación; un espacio mayor de direcciones no evita por sí solo todos los problemas de operación.

## 1:25–1:45 · Diapositiva 6 · Propuesta IPv8

La presentación muestra el planteamiento anterior como prefijo ASN más host. La terminología actual es Route Number y Local Address. Mantendré el ejemplo para que se vea el cambio de escritura. Nuestra demo representa esos campos, pero no instala servicios IPv8 ni configura ningún router.

## 1:45–2:00 · Diapositiva 7 · ASN

Un sistema autónomo es un dominio con una política de encaminamiento común. Su ASN es un identificador, no la dirección de un ordenador. Voy a utilizar el número sesenta y cuatro mil cuatrocientos noventa y seis, reservado para documentación.

## 2:00–2:15 · Diapositiva 8 · Resolución local

En Ethernet, ARP averigua la MAC del siguiente salto IPv4. Si el destino está lejos, normalmente hablamos primero con el router. La propuesta ARP8 añade información sobre el vecino. Conviene distinguir esa información de una prueba de conectividad completa.

## 2:15–2:35 · Diapositiva 9 · Modelo histórico

Este esquema representa la revisión cero dos: primero se prueba ARP8 y, si falta respuesta, se prueba ARP4 a los cincuenta milisegundos. La primera respuesta determina lo registrado. Lo voy a simular con tiempos inventados, sin enviar tráfico. No es una implementación completa de la revisión actual.

## 2:35–3:40 · Terminal · Demostración

[Cambia a la terminal, letra grande. Ejecuta `python demo_ipv8.py`.]

La primera línea aclara que estamos trabajando sin tráfico de red. Aquí aparece el mismo valor con dos notaciones: la antigua con ocho octetos y la nueva con guion. Debajo tenemos su representación numérica y recuperamos los dos campos originales. Eso comprueba la conversión.

[Señala las líneas histórica, canónica y recuperación. Pausa breve.]

Ahora mira los casos de vecinos. La respuesta ARP8 rápida selecciona IPv8. Cuando solo llega ARP4, selecciona IPv4. Y en este tercer caso ARP8 llega tarde: gana ARP4. Si nadie responde, el resultado queda sin resolver; el programa no se inventa una capacidad.

[Ejecuta `python -m unittest -v test_demo_ipv8.py`. Señala `OK`.]

Las pruebas comprueban resultados conocidos y casos límite. Este OK verifica el ejercicio de Python, no certifica el protocolo ni demuestra que exista comunicación entre equipos reales.

## 3:40–4:00 · Diapositiva 10 · Subnetting

Volvemos a las diapositivas. Hay que actualizar esta: la revisión cero tres permite aplicar el prefijo a la dirección local. Por ejemplo, barra veinticuatro afecta a esa parte. El Route Number se identifica exactamente; no debemos sumar los dos campos y tratar el prefijo como una máscara cualquiera de sesenta y cuatro bits.

## 4:00–4:20 · Diapositiva 11 · Ecosistema

La propuesta incluye más piezas que las direcciones: descubrimiento, encaminamiento y gestión. Nuestra demo no reproduce ese conjunto. Además, el borrador nuevo incorpora reglas de transporte y contexto de red que este esquema simplificado no muestra. Por eso he separado la explicación histórica de la actualización.

## 4:20–4:40 · Diapositivas 12 y 13 · Balance y riesgos

IPv4 aporta experiencia operativa; IPv6 ofrece un espacio enorme y una especificación normalizada. IPv8 permite estudiar otra propuesta, pero este laboratorio no prueba rendimiento ni seguridad. El propio borrador describe implementaciones y ensayos; eso no equivale a aprobación de IETF ni a adopción general.

## 4:40–5:00 · Diapositiva 14 · Cierre

La conclusión es que debemos separar estándar, propuesta y simulación. Hemos comprobado conversiones y visto cómo influye el orden de las respuestas. El post desarrolla los pasos, incluye el código y enlaza las fuentes para contrastar cada versión. Gracias por ver el vídeo.

## Preparación y alternativa si algo falla

Abre de antemano la presentación y la carpeta de la demo. Ejecuta ambos comandos antes de grabar. Si tu intérprete se llama `py -3` o `python3`, sustituye `python` en ambos. Elimina notificaciones y aumenta la fuente de terminal. Reserva unos segundos para leer el resultado.

Si el comando falla durante la toma, corrige el problema y repite ese tramo. Puedes mostrar `evidencias/salida_demo.txt` como salida previamente obtenida, identificándola expresamente; no la presentes como una ejecución en directo. No generes voz sintética. Usa este texto para ensayar y luego explícalo con tus palabras.
