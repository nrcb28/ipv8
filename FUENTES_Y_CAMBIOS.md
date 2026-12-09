# Verificación de fuentes y versiones

Consulta: 2026-12-09, fecha de entrega en Europe/Madrid.

## Evidencia recuperada

Se leyeron los cuatro adjuntos del chat «Post y guion IPv8»: dossier de ocho páginas, presentación de 14 diapositivas y normas `a.pdf` (dos páginas) y `bb.pdf` (tres páginas). Las normas son imágenes; se revisaron las cinco páginas renderizadas. Algunas líneas originales están cortadas en el margen derecho: no se reconstruye el texto ausente.

El chat anterior anunciaba un post, un guion y una demo con rótulos de descarga, pero no proporcionó archivos recuperables de esos tres materiales. Los entregables de este paquete son nuevos y se basan en los adjuntos recuperados y las fuentes contrastadas; no se afirma haber recuperado aquel código.

No aparece un nombre confirmado de autor del trabajo en el contenido del dossier o las diapositivas. Los nombres visibles en capturas de las normas son ejemplos de terceros y no se reutilizan como autoría. Tampoco se utiliza el nombre de la carpeta del ordenador.

Actualización posterior: el usuario confirmó explícitamente la autoría como **Nicolas Riquelme Lozano** y facilitó [LinkedIn](https://www.linkedin.com/in/nicol%C3%A1s-riquelme-lozano9b981b251nrl284/) y [su listado de repositorios GitHub](https://github.com/nrcb28?tab=repositories). Se incorporan como datos proporcionados por el autor, sin afirmar una verificación externa de los perfiles. Repositorio concreto creado: https://github.com/nrcb28/ipv8.

## Registro IETF frente a texto del borrador

Fuente principal del estado: https://datatracker.ietf.org/doc/draft-thain-ipv8/

| Revisión | Fecha | Uso en este paquete |
|---|---|---|
| -00 | 14-04-2026 | Antecedente; no se utiliza para la demo |
| -01 | 15-04-2026 | Antecedente; no se utiliza para la demo |
| -02 | 17-04-2026 | Base de los adjuntos y del modelo didáctico ARP8 |
| -03 | 15-10-2026 | Última revisión listada al comprobar el registro |

La revisión -03 está activa como Internet-Draft individual. El registro indica IESG «I-D Exists», sin RFC stream definido. Su fecha de expiración indicada es 18-04-2027. La -02 indicaba 19-10-2026; no se debe confundir esa fecha histórica con la vigencia de la revisión actual.

El encabezado del texto declara intención Standards Track y menciona Internet Area Working Group. Eso no acredita adopción por un grupo de trabajo: para describir su estado se utiliza el registro oficial. Tampoco se deduce una revisión publicada -06 a partir de las referencias internas de -03, que incluyen esa cadena incluso para el documento central. La identidad comprobada del documento es -03. Esta inconsistencia editorial aconseja citar revisión y sección exactas.

## Cambios técnicos que afectan a los materiales

| Tema | Tratamiento anterior | Actualización y consecuencia |
|---|---|---|
| Dirección | ASN/routing prefix + host; ocho octetos | RN + LA; separador canónico con guion (§3) |
| Representación RN | Prefijo expresado en octetos | Con primer octeto cero se representa como entero decimal; en otro caso, cuatro octetos (§3.1) |
| Prefijos | Explicación genérica «ASN + host» | `/N` afecta solo a LA, máximo 32; RN no se subdivide por prefijos (§3.3) |
| Vecindad | Selección IPv4/IPv8 según primera respuesta | No extender ese esquema didáctico a todo el transporte actual; revisar RN primario, contexto y reglas de formato (§7 y apéndice A) |
| Direcciones repetidas | Los ejemplos distinguen por ASN | No repetir LA dentro del mismo dominio de broadcast aunque cambie RN (§4.6) |
| Transporte | Explicación resumida de transición | La revisión precisa forma compatible y encapsulación, preservación del RN origen y uso de VRF (apéndice A) |
| Implementaciones | Material inicial pide que existan y se validen | §9 declara código y pruebas independientes; es información del borrador, no una auditoría realizada aquí |

Esta tabla resume cambios relevantes, no es un diff completo ni una validación de conformidad. La demo no implementa los mecanismos de la última revisión: solo su representación de direcciones. El modelo de eventos corresponde a la explicación -02 y declara sus decisiones propias de timeout y empate.

## Referencias primarias

- [Versión -00](https://datatracker.ietf.org/doc/html/draft-thain-ipv8-00).
- [Versión -01](https://datatracker.ietf.org/doc/html/draft-thain-ipv8-01).
- [Versión -02](https://www.ietf.org/archive/id/draft-thain-ipv8-02.txt): secciones de direcciones y 2, descubrimiento y selección.
- [Versión -03](https://www.ietf.org/archive/id/draft-thain-ipv8-03.txt): §§3, 4.6, 7, 9 y apéndice A.
- [Anuncio de -03](https://mailarchive.ietf.org/arch/msg/i-d-announce/qUYlMh_we26WcPcAzmJxSDeMOqs/): 15 de octubre de 2026.
- [RFC 791](https://www.rfc-editor.org/rfc/rfc791): IPv4.
- [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200): IPv6.
- [RFC 826](https://www.rfc-editor.org/rfc/rfc826): ARP.
- [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861): Neighbor Discovery.
- [RFC 4632](https://www.rfc-editor.org/rfc/rfc4632): CIDR.
- [RFC 1930](https://www.rfc-editor.org/rfc/rfc1930): AS y política de routing.
- [RFC 5398](https://www.rfc-editor.org/rfc/rfc5398): ASN de documentación.
- [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737): direcciones IPv4 de documentación.

Las promesas de compatibilidad y las afirmaciones de implementación del borrador se atribuyen a sus autores. No se han ejecutado sus implementaciones, inspeccionado su código ni medido su adopción. No se mezclan este borrador y otros proyectos históricos o bibliotecas que también se llamen IPv8.

El autor confirmó posteriormente que la presentación y la documentación son propias y están revisadas. Esta confirmación acredita su declaración de procedencia; las diferencias técnicas entre -02 y -03 siguen documentadas arriba.
