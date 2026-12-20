import unittest

from multiverso import (
    obtener_heroes,
    contar_heroes,
    agregar_heroe,
    existe_heroe,
    transferir_heroe,
    buscar_heroe,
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
            "Tierra-Mística": ["Doctor Strange", "Wong", "Clea"]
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


    # --- Misión Vision: transferir héroes ---

    def test_transferir_heroe(self):
        resultado = transferir_heroe("Tierra-616", "Tierra-838", "Hulk")
        self.assertTrue(resultado)
        self.assertFalse(existe_heroe("Tierra-616", "Hulk"))
        self.assertTrue(existe_heroe("Tierra-838", "Hulk"))
        self.assertEqual(contar_heroes("Tierra-616"), 2)
        self.assertEqual(contar_heroes("Tierra-838"), 3)

    def test_transferir_a_universo_nuevo(self):
        self.assertTrue(
            transferir_heroe("Tierra-616", "Tierra-Nueva", "Thor")
        )
        self.assertEqual(obtener_heroes("Tierra-Nueva"), ["Thor"])

    def test_transferir_heroe_inexistente(self):
        self.assertFalse(
            transferir_heroe("Tierra-616", "Tierra-838", "Thanos")
        )
        self.assertEqual(contar_heroes("Tierra-616"), 3)
        self.assertEqual(contar_heroes("Tierra-838"), 2)

    def test_transferir_sin_duplicar(self):
        # Spider-Man ya existe en Tierra-120703: no se duplica ni se pierde
        self.assertFalse(
            transferir_heroe("Tierra-199999", "Tierra-120703", "Spider-Man")
        )
        self.assertTrue(existe_heroe("Tierra-199999", "Spider-Man"))
        self.assertEqual(
            obtener_heroes("Tierra-120703").count("Spider-Man"), 1
        )


    # --- Reto individual: Misión Doctor Strange - buscar universos ---

    def test_buscar_heroe_en_varios_universos(self):
        """Funcionamiento normal: un héroe presente en varios universos."""
        self.assertEqual(
            buscar_heroe("Spider-Man"),
            ["Tierra-199999", "Tierra-120703"]
        )
        self.assertEqual(
            buscar_heroe("Thor"),
            ["Tierra-616", "Tierra-Asgard"]
        )

    def test_buscar_heroe_inexistente(self):
        """Caso límite: héroe que no está en ningún universo."""
        self.assertEqual(buscar_heroe("Thanos"), [])
        self.assertEqual(buscar_heroe(""), [])

    def test_buscar_heroe_tras_transferencia(self):
        """Caso límite: la búsqueda refleja los cambios del multiverso."""
        transferir_heroe("Tierra-616", "Tierra-838", "Hulk")
        self.assertEqual(buscar_heroe("Hulk"), ["Tierra-838"])

    def test_buscar_heroe_dato_incorrecto(self):
        """Situación incorrecta: el nombre no es un texto."""
        with self.assertRaises(TypeError):
            buscar_heroe(None)
        with self.assertRaises(TypeError):
            buscar_heroe(["Thor"])

    def test_buscar_heroe_distingue_mayusculas(self):
        """Situación incorrecta: un nombre mal escrito no encuentra nada."""
        self.assertEqual(buscar_heroe("thor"), [])


if __name__ == "__main__":
    unittest.main()
