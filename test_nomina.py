import unittest
from unittest.mock import patch

from nomina import (
    calcular_nomina,
    clasificar_sueldo_neto,
    solicitar_decimal,
    solicitar_entero_rango,
    validar_cedula,
)


class PruebasCedula(unittest.TestCase):
    def test_cedula_valida_del_enunciado(self):
        self.assertTrue(validar_cedula("1710034065"))

    def test_rechaza_digito_verificador_incorrecto(self):
        self.assertFalse(validar_cedula("1710034066"))

    def test_rechaza_longitud_incorrecta(self):
        self.assertFalse(validar_cedula("171003406"))

    def test_rechaza_letras(self):
        self.assertFalse(validar_cedula("17100340A5"))

    def test_rechaza_provincia_incorrecta(self):
        self.assertFalse(validar_cedula("2510034065"))

    def test_rechaza_tercer_digito_mayor_o_igual_a_seis(self):
        self.assertFalse(validar_cedula("1760034065"))


class PruebasCalculos(unittest.TestCase):
    def test_calculos_completos(self):
        resultado = calcular_nomina(600, 10, 50, 100)
        self.assertAlmostEqual(resultado["valor_hora"], 2.50)
        self.assertAlmostEqual(resultado["pago_horas_extra"], 37.50)
        self.assertAlmostEqual(resultado["total_ingresos"], 687.50)
        self.assertAlmostEqual(resultado["aporte_iess"], 64.96875)
        self.assertAlmostEqual(resultado["total_descuentos"], 164.96875)
        self.assertAlmostEqual(resultado["sueldo_neto"], 522.53125)
        self.assertEqual(resultado["rango"], "Medio")

    def test_rechaza_sueldo_cero(self):
        with self.assertRaises(ValueError):
            calcular_nomina(0, 0, 0, 0)

    def test_rechaza_horas_extra_negativas(self):
        with self.assertRaises(ValueError):
            calcular_nomina(600, -1, 0, 0)

    def test_rechaza_mas_de_sesenta_horas_extra(self):
        with self.assertRaises(ValueError):
            calcular_nomina(600, 61, 0, 0)

    def test_rechaza_anticipos_mayores_a_ingresos(self):
        with self.assertRaises(ValueError):
            calcular_nomina(600, 0, 0, 601)


class PruebasRangos(unittest.TestCase):
    def test_limites_de_los_rangos(self):
        self.assertEqual(clasificar_sueldo_neto(499.99), "Bajo")
        self.assertEqual(clasificar_sueldo_neto(500), "Medio")
        self.assertEqual(clasificar_sueldo_neto(1000), "Medio")
        self.assertEqual(clasificar_sueldo_neto(1000.01), "Alto")


class PruebasManejoDeEntradas(unittest.TestCase):
    @patch("builtins.print")
    @patch("builtins.input", side_effect=["letras", "10"])
    def test_entero_incorrecto_no_cierra_el_programa(self, entrada, salida):
        self.assertEqual(solicitar_entero_rango("Horas: ", 0, 60), 10)
        salida.assert_called()

    @patch("builtins.print")
    @patch("builtins.input", side_effect=["texto", "550,25"])
    def test_decimal_incorrecto_y_coma_decimal(self, entrada, salida):
        self.assertAlmostEqual(solicitar_decimal("Sueldo: ", minimo=0), 550.25)
        salida.assert_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
