import unittest

import calc
from calc import add


class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class TestMod(unittest.TestCase):
    def setUp(self):
        # On passe par le module plutôt que `from calc import mod` : l'absence
        # de mod ne doit faire échouer que les tests de mod, pas tout le fichier.
        if not hasattr(calc, "mod"):
            self.fail("calc.mod n'existe pas encore dans calc.py")

    def test_reste_positif(self):
        self.assertEqual(calc.mod(7, 3), 1)

    def test_dividende_negatif_signe_du_diviseur(self):
        self.assertEqual(calc.mod(-7, 3), 2)

    def test_diviseur_negatif_signe_du_diviseur(self):
        self.assertEqual(calc.mod(7, -3), -2)

    def test_reste_nul(self):
        self.assertEqual(calc.mod(6, 3), 0)

    def test_diviseur_zero_leve_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            calc.mod(5, 0)


if __name__ == "__main__":
    unittest.main()
