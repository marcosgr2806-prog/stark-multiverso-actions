# STARK MULTIVERSO
# Sistema de gestión de héroes

universos = {
    "Tierra-616": ["Iron Man", "Thor", "Hulk"],
    "Tierra-838": ["Doctor Strange", "Capitana Marvel"],
    "Tierra-199999": ["Spider-Man", "Ant-Man"],
    "Tierra-120703": ["Spider-Man", "Gwen Stacy"],
    "Tierra-Asgard": ["Thor", "Loki", "Valquiria"],
    "Tierra-Arácnida": ["Miles Morales", "Spider-Gwen"],
    "Tierra-Mística": ["Doctor Strange", "Wong", "Clea"]
}


def obtener_heroes(universo):
    """Devuelve los héroes de un universo."""
    return universos.get(universo, [])


def contar_heroes(universo):
    """Cuenta cuántos héroes tiene un universo."""
    return len(obtener_heroes(universo))


def agregar_heroe(universo, heroe):
    """Incorpora un héroe a un universo."""
    if universo not in universos:
        universos[universo] = []
    if heroe not in universos[universo]:
        universos[universo].append(heroe)
    return universos[universo]


def existe_heroe(universo, heroe):
    """Comprueba si un héroe existe en un universo."""
    return heroe in obtener_heroes(universo)



def transferir_heroe(origen, destino, heroe):
    """Traslada un héroe de un universo a otro.

    Devuelve True si el traslado se realiza. Devuelve False, sin modificar
    nada, si el origen no existe, el héroe no está en el origen, el origen y
    el destino son el mismo universo o el héroe ya está en el destino
    (así nunca se duplica ni se pierde un héroe).
    """
    if origen == destino or not existe_heroe(origen, heroe):
        return False
    if existe_heroe(destino, heroe):
        return False
    universos[origen].remove(heroe)
    agregar_heroe(destino, heroe)
    return True



def buscar_heroe(heroe):
    """Devuelve la lista de universos en los que aparece un héroe.

    La búsqueda es exacta y respeta el orden del diccionario. Si el héroe no
    aparece en ningún universo, devuelve una lista vacía. Si el dato recibido
    no es un texto, lanza TypeError.
    """
    if not isinstance(heroe, str):
        raise TypeError("El nombre del héroe debe ser un texto")
    return [
        universo
        for universo, heroes in universos.items()
        if heroe in heroes
    ]


if __name__ == "__main__":
    print("=== SISTEMA STARK MULTIVERSO ===")
    for nombre in universos:
        print(f"{nombre}: {contar_heroes(nombre)} héroes")
