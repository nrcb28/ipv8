# IPv8 frente a IPv4 e IPv6: direcciones y demo en Python

Proyecto didáctico de **Nicolas Riquelme Lozano** para Tech Riders.

[LinkedIn](https://www.linkedin.com/in/nicol%C3%A1s-riquelme-lozano9b981b251nrl284/) · [Post paso a paso](IPv8-frente-a-IPv4-e-IPv6.md) · [Guion del vídeo](GUION_VIDEO.md)

## Ejecutar

Requiere Python 3.9 o posterior. Solo biblioteca estándar, sin instalaciones adicionales ni permisos de administrador.

```console
python demo_ipv8.py
python -m unittest -v test_demo_ipv8.py
python demo_ipv8.py --rn 64497 --local 192.0.2.10
```

En Windows puedes usar `py -3`; en Linux/macOS, `python3`, según tu instalación.

## Qué demuestra

- Conversión de dos campos de 32 bits a un valor de 64 bits y recuperación de sus entradas.
- Representación histórica -02 y canónica -03, etiquetadas por separado.
- Modelo didáctico de respuestas ARP8/ARP4 basado en -02, con respuestas rápidas, tardías y ausentes.
- Siete pruebas automáticas de resultados y casos límite, ejecutadas con éxito.

**Es una simulación offline. No envía paquetes, no modifica interfaces y no implementa ni certifica el protocolo IPv8.** El timeout y el desempate son decisiones del ejercicio.

## Materiales

- [Post técnico](IPv8-frente-a-IPv4-e-IPv6.md)
- [Guion hablado de unos cinco minutos](GUION_VIDEO.md)
- [Descripción del vídeo](DESCRIPCION_VIDEO.md)
- [Fuentes y diferencias entre versiones](FUENTES_Y_CAMBIOS.md)
- [Aclaraciones para la presentación original](ACTUALIZACION_DIAPOSITIVAS.md)
- [Salida real de la demo](evidencias/salida_demo.txt)
- [Pruebas ejecutadas](evidencias/pruebas.txt)

La presentación y el dossier originales se conservan en el paquete local de entrega. Las normas del curso no se publican en este repositorio.

## Estado

Estado IETF comprobado el 09-12-2026: `draft-thain-ipv8-03` es un borrador individual, no un estándar aprobado. La presentación de partida se basa en -02; las notas explican las diferencias.

[Registro oficial IETF](https://datatracker.ietf.org/doc/draft-thain-ipv8/)

Pendiente: recibir y revisar el vídeo del autor, completar su URL real y la del post publicado, y realizar la entrega en Stream/Excel. Los marcadores pendientes no son enlaces definitivos.

## Experimentar con el prefijo local

Ejecuta `python demo_ipv8.py --local 192.0.2.130 --prefix 25`. La red local pasa a 192.0.2.128/25. Prueba también 0 y 32 y observa qué bits cambian. El RN se conserva.
