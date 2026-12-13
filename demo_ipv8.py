"""Laboratorio offline: formatos -02/-03 y modelo didactico ARP8 de -02.

No envia paquetes, no cambia interfaces y no implementa la suite IPv8.
Python 3.9+; solo biblioteca estandar. Ver README.md y FUENTES_Y_CAMBIOS.md.
"""
import argparse
from ipaddress import IPv4Address, IPv4Network


def uint32(value):
    if type(value) is not int or not 0 <= value <= 0xFFFFFFFF:
        raise ValueError("El campo debe ser un entero entre 0 y 4294967295")
    return value


def address(rn, local):
    """Par matematico de 64 bits; no es una cabecera de paquete."""
    return (uint32(rn) << 32) | int(IPv4Address(local))


def split_address(value):
    if type(value) is not int or not 0 <= value <= 0xFFFFFFFFFFFFFFFF:
        raise ValueError("La direccion debe ser un entero sin signo de 64 bits")
    return value >> 32, str(IPv4Address(value & 0xFFFFFFFF))


def render(rn, local, revision="03"):
    uint32(rn)
    local = str(IPv4Address(local))
    if revision == "02":
        return f"{IPv4Address(rn)}.{local}"
    if revision != "03":
        raise ValueError("Revision no soportada")
    left = str(rn) if rn < (1 << 24) else str(IPv4Address(rn))
    return f"{left}-{local}"


def local_prefix(rn, cidr):
    """/N solo se aplica a LA; no comprueba asignacion publica del RN."""
    net = IPv4Network(cidr, strict=False)
    return f"{render(rn, str(net.network_address))}/{net.prefixlen}"


def discover_02(arp8_ms=None, arp4_delay_ms=None, timeout_ms=200):
    """Modelo de eventos -02, no conformidad de protocolo.

    ARP8 responde en tiempo absoluto desde t=0. ARP4 responde tras la
    sonda de t=50, si sigue sin haber respuesta. Timeout de 200 ms y
    desempate a favor de ARP4 son decisiones de este laboratorio.
    None significa que esa respuesta no llega.
    """
    for value in (arp8_ms, arp4_delay_ms, timeout_ms):
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError("Los tiempos deben ser enteros no negativos")
    if timeout_ms is None:
        raise ValueError("Falta timeout")
    events = []
    if arp8_ms is not None:
        events.append((arp8_ms, 8))
    if arp4_delay_ms is not None and (arp8_ms is None or arp8_ms >= 50):
        events.append((50 + arp4_delay_ms, 4))
    events = [event for event in events if event[0] <= timeout_ms]
    return min(events) if events else (None, None)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rn", type=int, default=64496)
    parser.add_argument("--local", default="192.0.2.1")
    parser.add_argument("--prefix", type=int, default=24, metavar="N",
                        help="longitud del prefijo local entre 0 y 32 (por defecto 24)")
    args = parser.parse_args(argv)
    if not 0 <= args.prefix <= 32:
        parser.error("--prefix debe estar entre 0 y 32")
    try:
        packed = address(args.rn, args.local)
    except ValueError as exc:
        parser.error(str(exc))
    print("DEMO OFFLINE: calculos y simulacion; no se envia trafico")
    print("1. MISMO PAR DE 32 + 32 BITS, DOS NOTACIONES")
    print(f"RN decimal: {args.rn}; octetos: {IPv4Address(args.rn)}")
    print(f"Historica -02: {render(args.rn, args.local, '02')}")
    print(f"Canonica  -03: {render(args.rn, args.local)}")
    print(f"Par de 64 bits (hex): {packed:016x}")
    print(f"Recuperacion: RN={split_address(packed)[0]}, LA={split_address(packed)[1]}")
    print(f"Ejemplo RN cero: {render(0, args.local)}")
    print(f"Prefijo LA /{args.prefix}: {local_prefix(args.rn, args.local + '/' + str(args.prefix))}")
    print("2. ARP8: MODELO HISTORICO -02, TIEMPOS SIMULADOS")
    cases = [("Vecino con respuesta ARP8", 10, 5),
             ("Solo respuesta ARP4", None, 10),
             ("ARP8 tardio; ARP4 gana", 100, 10),
             ("Sin respuestas", None, None)]
    cache = {}
    for label, t8, delay4 in cases:
        moment, version = discover_02(t8, delay4)
        if version is None:
            print(f"{label}: sin resolver; no inventamos capacidad")
        else:
            cache[label] = version
            print(f"{label}: t={moment} ms -> IPv{version}")
    print(f"Reutilizacion de cache (sin nueva sonda): IPv{cache[cases[0][0]]}")
    print("La simulacion -02 no modela RN primario, VRF ni encapsulacion de -03.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
