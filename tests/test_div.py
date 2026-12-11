import unittest

from calc import div


class TestDiv(unittest.TestCase):
    def test_div_quotient_entier(self):
        self.assertEqual(div(7, 2), 3)

    def test_div_negatif_au_numerateur_arrondit_vers_moins_l_infini(self):
        self.assertEqual(div(-7, 2), -4)

    def test_div_negatif_au_denominateur_arrondit_vers_moins_l_infini(self):
        self.assertEqual(div(7, -2), -4)

    def test_div_exacte(self):
        self.assertEqual(div(6, 3), 2)

    def test_div_par_zero_leve_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            div(7, 0)


if __name__ == "__main__":
    unittest.main()
