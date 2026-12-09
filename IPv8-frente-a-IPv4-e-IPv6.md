# IPv8 frente a IPv4 e IPv6: direcciones y demo en Python

**Vídeo del tutorial en Microsoft Stream:** PENDIENTE DE GRABAR Y AÑADIR EL ENLACE REAL.

Revisión técnica: 9 de diciembre de 2026. Ejercicio didáctico para Tech Riders.

## El problema: comparar sin confundir propuesta y estándar

Al encontrar el nombre IPv8 es fácil pensar que estamos ante el sustituto oficial de IPv6. Esa conclusión sería incorrecta. Vamos a comparar las direcciones, explicar el papel de ASN y ARP y ejecutar un pequeño laboratorio que permite comprobar números y decisiones sin instalar una red experimental.

Al terminar podrás obtener dos representaciones de una misma dirección de ejemplo, recuperar sus campos y observar qué ocurre cuando cambia el orden de las respuestas de los vecinos. El resultado práctico es la salida de un programa local: no demuestra conectividad IPv8 real.

## IPv4, IPv6 y la propuesta IPv8

| Aspecto | IPv4 | IPv6 | IPv8 de Thain |
|---|---|---|---|
| Direcciones | 32 bits | 128 bits | 64 bits propuestos |
| Ejemplo | `192.0.2.1` | `2001:db8::1` | Ver las dos versiones debajo |
| Descubrimiento local | ARP en Ethernet | Neighbor Discovery, mediante ICMPv6 | ARP8 dentro de la propuesta |
| Situación | Estándar | Estándar | Borrador individual |

IPv4 ofrece un espacio teórico de 2³² direcciones; no todas son públicas y utilizables. Su formato de cuatro octetos resulta familiar. IPv6 amplía el espacio a 2¹²⁸ y utiliza una cabecera base de 40 bytes. Son especificaciones distintas: no basta con cambiar el texto de una dirección para transformar una red. Fuentes: [RFC 791](https://www.rfc-editor.org/rfc/rfc791) y [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200).

En Ethernet, ARP permite averiguar la MAC del siguiente salto IPv4. Si el destino está fuera de la red local, normalmente se resuelve la MAC del router, no la del destino remoto. IPv6 emplea Neighbor Discovery, que también cubre descubrimiento de routers y comprobación de accesibilidad. Fuentes: [RFC 826](https://www.rfc-editor.org/rfc/rfc826) y [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861).

Un sistema autónomo agrupa redes bajo una política de encaminamiento común; su ASN lo identifica. No es lo mismo un ASN que una dirección de un equipo. El ASN 64496 usado aquí pertenece al rango reservado para documentación. Véanse [RFC 1930](https://www.rfc-editor.org/rfc/rfc1930) y [RFC 5398](https://www.rfc-editor.org/rfc/rfc5398).

## Qué versión estamos explicando

La presentación de partida utiliza `draft-thain-ipv8-02`, del 17 de abril de 2026. El [Datatracker](https://datatracker.ietf.org/doc/draft-thain-ipv8/) muestra como última revisión la `-03`, del 15 de octubre de 2026, activa y con vencimiento indicado el 18 de abril de 2027. Su registro dice **Internet-Draft individual**: estar alojado en IETF no implica aprobación. La intención «Standards Track» escrita en el documento tampoco equivale a ser estándar.

En `-02`, el ejemplo de la presentación es `0.0.251.240.192.0.2.1`: prefijo ASN y host. En `-03` se emplean los términos **Route Number (RN)** y **Local Address (LA)**, con formato canónico `64496-192.0.2.1`. El guion separa ambos campos; no cambia su suma de 32 + 32 bits. No todos los RN deben interpretarse como ASN públicos. El `/N` se aplica a LA y admite hasta 32; RN se compara de forma exacta. La revisión también exige LA única por dominio de broadcast, aunque cambie RN. Fuentes: [borrador -02](https://www.ietf.org/archive/id/draft-thain-ipv8-02.txt) y [borrador -03, secciones 3, 4.6 y apéndice A](https://www.ietf.org/archive/id/draft-thain-ipv8-03.txt).

## Laboratorio paso a paso

### 1. Preparar los archivos

Necesitas Python 3.9 o posterior y los archivos `demo_ipv8.py` y `test_demo_ipv8.py` del paquete que acompaña a este post. No hay dependencias externas, servicios, claves ni permisos de administrador. Guarda los dos archivos juntos y abre una terminal en esa carpeta.

Comprueba el intérprete:

```console
python --version
```

En Windows puedes usar `py -3` si es el lanzador disponible; en macOS o Linux, `python3`. Utiliza el mismo intérprete en todos los pasos.

### 2. Ejecutar el ejemplo

```console
python demo_ipv8.py
```

La primera parte produce:

```text
RN decimal: 64496; octetos: 0.0.251.240
Historica -02: 0.0.251.240.192.0.2.1
Canonica  -03: 64496-192.0.2.1
Par de 64 bits (hex): 0000fbf0c0000201
Recuperacion: RN=64496, LA=192.0.2.1
Ejemplo RN cero: 0-192.0.2.1
Prefijo LA /24: 64496-192.0.2.0/24
```

Podemos comprobarlo a mano: `251 × 256 + 240 = 64496`. El programa coloca ese entero en los 32 bits superiores y la dirección local en los inferiores. Después separa el valor y recupera las entradas. Esta comprobación de ida y vuelta detecta pérdidas de información; no construye una cabecera de red.

### 3. Cambiar una entrada

```console
python demo_ipv8.py --rn 64497 --local 192.0.2.10
```

Ahora deben aparecer `0.0.251.241.192.0.2.10` y `64497-192.0.2.10`. Cambia un solo dato cada vez y observa qué parte de la salida varía. Las direcciones `192.0.2.0/24` están reservadas para documentación; no son destinos que debas intentar alcanzar por Internet. Fuente: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737).

### 4. Observar el modelo ARP8 histórico

La segunda parte ilustra la secuencia descrita por `-02`, sección 2: sonda ARP8 inicial y alternativa ARP4 a los 50 ms si sigue sin respuesta. El ejemplo calcula eventos; no espera tiempo real ni manda solicitudes.

| Caso de laboratorio | Llegada simulada | Resultado |
|---|---|---|
| Respuesta ARP8 rápida | 10 ms | IPv8 |
| Solo respuesta ARP4 | 50 + 10 = 60 ms | IPv4 |
| ARP8 tarda 100 ms; ARP4 llega a 60 | 60 ms | IPv4 |
| Nadie responde | Sin respuesta | Sin resolver |

El tercer caso enseña por qué «soporta IPv8» y «la primera respuesta observada fue ARP8» no son afirmaciones equivalentes. El programa guarda los resultados de esta ejecución en un diccionario y muestra una consulta posterior sin nueva sonda. No implementa caducidad de caché.

El límite de espera de 200 ms y la preferencia por ARP4 en un empate exacto son decisiones del ejercicio, no requisitos atribuidos al borrador. Tampoco se modelan las reglas de transporte de `-03`: esa revisión no debe resumirse únicamente como «vecino compatible implica paquete versión 8».

### 5. Comprobar resultados y entradas incorrectas

```console
python -m unittest -v test_demo_ipv8.py
python demo_ipv8.py --rn -1
```

El primer comando debe terminar en `OK`. El segundo debe rechazar el valor y salir con error: eso es el resultado esperado. Las pruebas incluyen valores conocidos, límites numéricos, representación, prefijos, respuestas tardías y ausencia de respuestas. La salida completa de referencia está en `evidencias/salida_demo.txt`.

## Subnetting, ventajas y límites

En IPv4 se usan prefijos CIDR como `/24`; las clases A, B y C son una explicación histórica, no la base del direccionamiento actual. En IPv6 también hay prefijos, aunque no hay que trasladar automáticamente todas las reglas de IPv4. Fuente: [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632).

El atractivo de la propuesta estudiada está en explorar otra organización de las direcciones y la convivencia con redes existentes. Pero nuestra conversión de enteros no demuestra ventajas de rendimiento, seguridad, coste ni interoperabilidad. Harían falta experimentos de red con implementaciones, versiones y condiciones documentadas. Tampoco hay que presentar IPv6 como un experimento equivalente a un Internet-Draft.

## Problemas encontrados y recomendaciones

El principal problema del material inicial era temporal: la presentación describe una revisión anterior. Por eso cada salida está etiquetada y el bloque ARP8 conserva explícitamente su alcance histórico. Otro error posible sería convertir el silencio de un vecino en «solo IPv4»; aquí la ausencia de respuesta queda sin resolver.

Si aparece «Python no encontrado», instala o selecciona un intérprete y vuelve a comprobar su versión. Si la terminal no encuentra el archivo, abre la carpeta extraída del ZIP antes de ejecutar. Si una dirección es rechazada, revisa sus cuatro octetos; cada uno debe estar entre 0 y 255.

Para seguir investigando: ¿qué resultados cambiarían al introducir pérdida de respuestas? ¿Cómo demostraríamos interoperabilidad con capturas reales? ¿Qué habría que medir antes de afirmar que una transición es sencilla? Un buen experimento distingue lo calculado, lo simulado y lo observado en una red.

## Autoría y recursos

- Autor: **Nicolas Riquelme Lozano**.
- LinkedIn: [Nicolas Riquelme Lozano](https://www.linkedin.com/in/nicol%C3%A1s-riquelme-lozano9b981b251nrl284/).
- GitHub del autor: [nrcb28, repositorios](https://github.com/nrcb28?tab=repositories).
- Repositorio con el código IPv8: [nrcb28/ipv8](https://github.com/nrcb28/ipv8).
- Código local: [demo_ipv8.py](demo_ipv8.py) y [pruebas](test_demo_ipv8.py).
- Fuentes y diferencias de versión: [FUENTES_Y_CAMBIOS.md](FUENTES_Y_CAMBIOS.md).
- Palabras clave SEO: IPv8, IPv4, IPv6, ASN, ARP8, Python, redes, Internet-Draft, direccionamiento IP.

Los enlaces locales sirven dentro del paquete. Antes de publicar, deben sustituirse o acompañarse de las URL reales de los recursos alojados.
