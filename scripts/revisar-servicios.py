#!/usr/bin/env python3
# Revisa si los servicios de un servidor están respondiendo
# Autor: Henver Baquero
# Fecha: 26/12/2026
#
# Uso: python3 revisar-servicios.py 192.168.1.10

import socket
import sys

SERVICIOS = {
    "SSH": 22,
    "DNS": 53,
    "HTTP": 80,
    "HTTPS": 443,
    "MySQL": 3306,
}


def responde(servidor, puerto):
    """Intenta abrir una conexión TCP. Si no contesta en 2 segundos, se da por caído."""
    try:
        with socket.create_connection((servidor, puerto), timeout=2):
            return True
    except OSError:
        return False


# Si no se indica un servidor, revisa el propio equipo
servidor = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
activos = 0

print(f"Revisando {servidor}")
for nombre, puerto in SERVICIOS.items():
    if responde(servidor, puerto):
        estado = "activo"
        activos += 1
    else:
        estado = "no responde"
    print(f"{nombre:<6} puerto {puerto:<5} {estado}")

print(f"{activos} de {len(SERVICIOS)} servicios activos")
