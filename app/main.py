
"""Portal de pedidos de Comercial Andina."""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer

APP_VERSION = os.environ.get("APP_VERSION", "1.0")

LIMITES_PREDETERMINADOS = {
    "1.0": 10,
    "2.0": 20,
}


def estado_por_tiempo(milisegundos):
    if milisegundos < 0:
        raise ValueError("El tiempo no puede ser negativo")
    return "saludable" if milisegundos <= 500 else "revisar"


def obtener_limite_pedidos():
    predeterminado = LIMITES_PREDETERMINADOS.get(APP_VERSION)

    if predeterminado is None:
        raise ValueError("Versión no soportada")

    limite = os.environ.get("LIMITE_PEDIDOS")

    if limite is None:
        return predeterminado

    limite = int(limite)

    if limite < 0:
        raise ValueError("El límite no puede ser negativo")

    return limite


class Manejador(BaseHTTPRequestHandler):

    def do_GET(self):
        entorno = os.environ.get("APP_ENV", "local")

        if self.path == "/salud":

            mantenimiento = (
                os.environ.get("MAINTENANCE_MODE", "false").lower()
                == "true"
            )

            respuesta = {
                "aplicacion": "portal-pedidos",
                "estado": "mantenimiento" if mantenimiento else "activo",
                "version": APP_VERSION,
                "entorno": entorno
            }

            codigo = 503 if mantenimiento else 200

        elif self.path == "/pedidos/limite":

            try:
                respuesta = {
                    "aplicacion": "portal-pedidos",
                    "version": APP_VERSION,
                    "entorno": entorno,
                    "limite_pedidos": obtener_limite_pedidos()
                }
                codigo = 200

            except (ValueError, TypeError):
                respuesta = {
                    "error": "Configuración de límite inválida"
                }
                codigo = 400

        elif self.path == "/":

            respuesta = {
                "aplicacion": "portal-pedidos",
                "estado": "activo",
                "version": APP_VERSION,
                "entorno": entorno
            }
            codigo = 200

        else:
            self.send_error(404, "Ruta no encontrada")
            return

        datos = json.dumps(respuesta).encode("utf-8")

        self.send_response(codigo)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", "8080"))

    print(f"Portal de ejemplo disponible en http://localhost:{puerto}")

    HTTPServer(("0.0.0.0", puerto), Manejador).serve_forever()
