def add(a, b):
    return a + b


def mod(a, b):
    # Reste selon l'opérateur % de Python : le résultat a le signe de b.
    # Si b vaut 0, Python lève ZeroDivisionError, non interceptée ici.
    return a % b
