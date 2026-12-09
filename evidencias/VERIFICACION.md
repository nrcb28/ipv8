# Verificación ejecutada

Fecha de preparación: 2026-12-09.

Entorno: Windows, Python 3.12.14, biblioteca estándar.

Título: 55 caracteres (máximo 80). Resumen del vídeo: 117 caracteres (máximo 140).

- `python demo_ipv8.py`: salida 0; evidencia `salida_demo.txt`.
- `python -m unittest -v test_demo_ipv8.py`: salida 0; evidencia `pruebas.txt`.
- `python demo_ipv8.py --rn 64497 --local 192.0.2.10`: salida 0; evidencia `salida_variante.txt`.
- `python demo_ipv8.py --rn -1`: salida 2; evidencia `entrada_invalida.txt`.

Las siete pruebas unittest terminaron en OK. Incluyen subcasos de frontera y eventos. La entrada inválida se rechazó con el código 2 esperado. No se verificó conectividad IPv8 real ni se ejecutó código de los autores del borrador.

La duración del guion es una planificación, no una medición de voz grabada. La presentación original se inspeccionó por contenido; no se modificó ni se declara actualizada a -03. Las normas PDF se revisaron visualmente.
