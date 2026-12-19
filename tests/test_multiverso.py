import unittest

from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    universos
)


class TestMultiverso(unittest.TestCase):

    def setUp(self):
        """Restaurar los datos antes de cada prueba."""
        universos.clear()
        universos.update({
            "Tierra-616": ["Iron Man", "Thor", "Hulk"],
            "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
            "Tierra-199999": ["Spider-Man", "Ant-Man"],
            "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
            "Tierra-Asgard": ["Thor", "Loki", "Valquiria"],
            "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
            "Tierra-Mística": ["Doctor Strange", "Wong", "Doctor Strange"]
        })

    def test_contar_heroes(self):
        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_obtener_heroes(self):
        self.assertIn(
            "Thor",
            obtener_heroes("Tierra-616")
        )

    def test_agregar_heroe(self):
        agregar_heroe("Tierra-616", "Hawkeye")
        self.assertTrue(
            existe_heroe("Tierra-616", "Hawkeye")
        )

    def test_evitar_duplicados(self):
        agregar_heroe("Tierra-616", "Thor")
        self.assertEqual(
            contar_heroes("Tierra-616"), 3
        )

    def test_universo_inexistente(self):
        self.assertEqual(
            obtener_heroes("Tierra-999"), []
        )


    def test_universo_spiderman(self):
        self.assertEqual(
            contar_heroes("Tierra-120703"), 2
        )


    def test_universo_asgard(self):
        self.assertEqual(
            contar_heroes("Tierra-Asgard"), 3
        )
        self.assertTrue(
            existe_heroe("Tierra-Asgard", "Valquiria")
        )

    def test_universo_aracnido(self):
        self.assertEqual(
            contar_heroes("Tierra-Arácnida"), 2
        )
        self.assertIn(
            "Miles Morales",
            obtener_heroes("Tierra-Arácnida")
        )
        )

    def test_universo_mistico(self):
        self.assertEqual(
            contar_heroes("Tierra-Mística"), 3
        )
        self.assertTrue(
            existe_heroe("Tierra-Mística", "Clea")
        )

    def test_sin_heroes_duplicados(self):
        for universo, heroes in universos.items():
            with self.subTest(universo=universo):
                self.assertEqual(
                    len(heroes), len(set(heroes)),
                    f"Héroe duplicado en {universo}"
                )


if __name__ == "__main__":
    unittest.main()
