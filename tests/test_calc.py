import unittest

from calc import add


class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)


class TestMul(unittest.TestCase):
    def test_mul(self):
        # Importé ici pour que seul ce test échoue tant que mul n'existe pas.
        from calc import mul

        self.assertEqual(mul(2, 3), 6)


if __name__ == "__main__":
    unittest.main()
