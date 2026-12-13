import io
import unittest
from contextlib import redirect_stdout, redirect_stderr
from demo_ipv8 import main


class Prefijo(unittest.TestCase):
    def test_limites(self):
        for bits, red in [(0, "0.0.0.0"), (25, "192.0.2.128"), (32, "192.0.2.130")]:
            with redirect_stdout(io.StringIO()) as salida:
                main(["--local", "192.0.2.130", "--prefix", str(bits)])
            self.assertIn(f"64496-{red}/{bits}", salida.getvalue())

    def test_fuera_de_rango(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            main(["--prefix", "33"])
        self.assertEqual(error.exception.code, 2)
