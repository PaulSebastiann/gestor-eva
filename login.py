from urllib.parse import urljoin, urlsplit

import requests
from bs4 import BeautifulSoup

from credenciales import obtener

URL = "https://auth-eva.puce.edu.ec/login?service=https%3A%2F%2Fssoserver2.puce.edu.ec%2F"


def iniciar_sesion():
    # 1. Pide la página del login (GET). La sesión guarda las cookies.
    sesion = requests.Session()
    r = sesion.get(URL, timeout=15)
    r.raise_for_status()
    form = BeautifulSoup(r.text, "html.parser").find("form")

    # 2. Copia las casillas ocultas y agrega las credenciales
    datos = {}
    for inp in form.find_all("input", type="hidden"):
        datos[inp.get("name")] = inp.get("value", "")
    datos["username"] = obtener("usuario")
    datos["password"] = obtener("clave")

    # 3. Entrega el formulario (POST)
    url_envio = urljoin(r.url, form.get("action", ""))
    respuesta = sesion.post(url_envio, data=datos, timeout=15)
    return sesion, respuesta


if __name__ == "__main__":
    sesion, respuesta = iniciar_sesion()
    print("Código:", respuesta.status_code)
    # Solo el servidor: la URL completa puede traer un ticket privado
    print("Servidor final:", urlsplit(respuesta.url).netloc)
