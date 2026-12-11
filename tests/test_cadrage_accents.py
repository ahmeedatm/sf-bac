import unittest

# Issue #26 (sous-issue de #22) : une issue dont la deuxième ligne contient « é, à, ç » traverse le pipeline de
# cadrage avec ces caractères inchangés, en UTF-8, sans remplacement ni perte.
#
# Point d'entrée supposé : `cadrage.cadrer(texte) -> str`. Le dépôt n'a pas encore ce module : le test échoue
# donc aujourd'hui parce que le comportement n'existe pas. Si le développeur choisit un autre nom, seul l'import
# ci-dessous change.

ENTREE = "Titre de l'issue\né, à, ç\nCorps de l'issue, sans accent."


class TestPassageDesAccents(unittest.TestCase):
    def test_accents_traversent_le_cadrage_sans_perte(self):
        try:
            from cadrage import cadrer
        except ImportError:
            self.fail("le module cadrage (fonction cadrer) n'existe pas encore : le pipeline de cadrage est à créer")

        sortie = cadrer(ENTREE)

        self.assertIsInstance(sortie, str)
        self.assertEqual(len(sortie), len(ENTREE), "la sortie n'a pas la longueur de l'entrée")
        for i, (attendu, obtenu) in enumerate(zip(ENTREE, sortie)):
            self.assertEqual(obtenu, attendu, f"caractère {i} : attendu {attendu!r}, obtenu {obtenu!r}")

    def test_deuxieme_ligne_gardee_en_utf8(self):
        try:
            from cadrage import cadrer
        except ImportError:
            self.fail("le module cadrage (fonction cadrer) n'existe pas encore : le pipeline de cadrage est à créer")

        sortie = cadrer(ENTREE)

        self.assertEqual(sortie.split("\n")[1], "é, à, ç")
        self.assertEqual(sortie.encode("utf-8"), ENTREE.encode("utf-8"))


if __name__ == "__main__":
    unittest.main()
