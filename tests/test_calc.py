import unittest

import calc
from calc import add


class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class TestMod(unittest.TestCase):
    # `mod` est appelé via `calc.mod` (et non importé en tête) : tant qu'il n'existe pas,
    # seuls les tests de `mod` échouent, pas tout le module.

    def test_reste_positif(self):
        self.assertEqual(calc.mod(7, 3), 1)

    def test_dividende_negatif_resultat_du_signe_de_b(self):
        self.assertEqual(calc.mod(-7, 3), 2)

    def test_diviseur_negatif_resultat_du_signe_de_b(self):
        self.assertEqual(calc.mod(7, -3), -2)

    def test_deux_negatifs(self):
        self.assertEqual(calc.mod(-7, -3), -1)

    def test_diviseur_zero_leve_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            calc.mod(7, 0)


if __name__ == "__main__":
    unittest.main()
