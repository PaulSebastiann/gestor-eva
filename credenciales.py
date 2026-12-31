from getpass import getpass

import keyring

SERVICIO = "gestor-eva"


def obtener(etiqueta):
    valor = keyring.get_password(SERVICIO, etiqueta)
    if valor is None:  # todavía no está guardado
        valor = getpass(f"Ingresa {etiqueta}: ")  # 1. pídelo con getpass
        keyring.set_password(SERVICIO, etiqueta, valor)  # 2. guárdalo en el llavero
    return valor  # 3. devuelve el dato


if __name__ == "__main__":
    for etiqueta in ("usuario", "clave"):
        obtener(etiqueta)
        print(etiqueta, "lista")

