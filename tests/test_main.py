
import unittest
import os
from unittest.mock import patch
from io import BytesIO
from app.main import estado_por_tiempo, Manejador


class PruebasEstado(unittest.TestCase):
    def test_respuesta_rapida(self):
        self.assertEqual(estado_por_tiempo(200), "saludable")

    def test_limite_aceptable(self):
        self.assertEqual(estado_por_tiempo(500), "saludable")

    def test_respuesta_lenta(self):
        self.assertEqual(estado_por_tiempo(750), "revisar")

    def test_rechaza_tiempo_negativo(self):
        with self.assertRaises(ValueError):
            estado_por_tiempo(-1)

    def test_supera_limite_aceptable(self):
        self.assertEqual(estado_por_tiempo(501), "revisar")


class PruebasMantenimiento(unittest.TestCase):

    def crear_manejador(self, ruta):
        manejador = object.__new__(Manejador)
        manejador.path = ruta
        manejador.wfile = BytesIO()
        manejador.respuesta = None

        def enviar_respuesta(codigo):
            manejador.respuesta = codigo

        manejador.send_response = enviar_respuesta
        manejador.send_header = lambda *args: None
        manejador.end_headers = lambda: None

        return manejador

    @patch.dict(os.environ, {"MAINTENANCE_MODE": "false"})
    def test_salud_activa(self):
        manejador = self.crear_manejador("/salud")
        manejador.do_GET()

        self.assertEqual(manejador.respuesta, 200)
        self.assertIn(
            '"estado": "activo"',
            manejador.wfile.getvalue().decode()
        )

    @patch.dict(os.environ, {"MAINTENANCE_MODE": "true"})
    def test_salud_mantenimiento(self):
        manejador = self.crear_manejador("/salud")
        manejador.do_GET()

        self.assertEqual(manejador.respuesta, 503)
        self.assertIn(
            '"estado": "mantenimiento"',
            manejador.wfile.getvalue().decode()
        )


if __name__ == "__main__":
    unittest.main()
