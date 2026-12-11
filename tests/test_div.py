import unittest

from calc import div


class TestDiv(unittest.TestCase):
    def test_div_retourne_le_quotient_reel(self):
        self.assertEqual(div(7, 2), 3.5)

    def test_div_retourne_un_float_meme_pour_des_entiers(self):
        resultat = div(6, 3)
        self.assertEqual(resultat, 2.0)
        self.assertIsInstance(resultat, float)

    def test_div_par_zero_leve_zero_division_error(self):
        with self.assertRaises(ZeroDivisionError):
            div(1, 0)


if __name__ == "__main__":
    unittest.main()
