import unittest
from edades import validar_edades

class TestValidarEdad(unittest.TestCase):

    def test_edad_valida(self):
        self.assertEqual(validar_edades(20), 20)

    def test_edad_negativa(self):
        with self.assertRaises(ValueError):
            validar_edades(-1)