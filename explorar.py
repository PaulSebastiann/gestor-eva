from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL = "https://auth-eva.puce.edu.ec/login?service=https%3A%2F%2Fssoserver2.puce.edu.ec%2F"


def main():
    r = requests.get(URL, timeout=15)
    r.raise_for_status()
    print("URL final:", r.url)
    sopa = BeautifulSoup(r.text, "html.parser")
    formularios = sopa.find_all("form")
    print("Formularios encontrados:", len(formularios))

    # Diccionario vacío antes del bucle
    datos = {}

    for i, form in enumerate(formularios, start=1):
        accion = form.get("action", "")
        print(f"\nFormulario #{i}")
        print("  action:", accion)

        # Convierte la ruta relativa del action en una URL completa
        url_envio = urljoin(r.url, accion)
        print("  URL de envío:", url_envio)

        inputs = form.find_all("input")
        for inp in inputs:
            nombre = inp.get("name", "(sin name)")
            tipo = inp.get("type", "text")
            print(f"    input -> name: {nombre}, type: {tipo}")

            # Solo nos interesan los campos ocultos
            if tipo == "hidden":
                valor = inp.get("value", "")
                datos[nombre] = valor

                # Indica si trae contenido, sin mostrar el valor real
                if valor:
                    print(f"{nombre}: con valor")
                else:
                    print(f"{nombre}: vacío")


if __name__ == "__main__":
    main()
