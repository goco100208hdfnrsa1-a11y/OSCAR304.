import unittest
"""convertir grados celsius a fehrenheit"""
def celsius_a_fahrenheit(celsius):
    return celsius * 9 / 5 + 32
class pruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celsius_a_fahrenheit(0),32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celsius_a_fahrenheit(37.2), 98.96)