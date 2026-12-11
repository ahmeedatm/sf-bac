def add(a, b):
    return a + b


def mod(a, b):
    """Reste de a par b, avec le signe du diviseur (comme `a % b` en Python).

    Lève ZeroDivisionError si b vaut 0.
    """
    return a % b
