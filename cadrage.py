"""Pipeline de cadrage d'une issue (issue #26).

Le texte traverse le pipeline sans transformation : aucun remplacement ni
perte de caractères, les accents (« é, à, ç », etc.) sont conservés tels quels
en UTF-8.
"""


def cadrer(texte: str) -> str:
    """Fait traverser `texte` au pipeline de cadrage et renvoie le résultat.

    Le texte est une chaîne Unicode : il est renvoyé à l'identique, caractère
    par caractère. L'encodage UTF-8 est explicite à la frontière d'E/S
    (voir `encoder_utf8` / `decoder_utf8`), pas réinterprété ici.
    """
    if not isinstance(texte, str):
        raise TypeError("cadrer attend une chaîne de caractères (str)")
    return texte


def encoder_utf8(texte: str) -> bytes:
    """Encode `texte` en UTF-8 strict (aucune substitution de caractères)."""
    return texte.encode("utf-8", errors="strict")


def decoder_utf8(donnees: bytes) -> str:
    """Décode `donnees` en UTF-8 strict (aucune substitution de caractères)."""
    return donnees.decode("utf-8", errors="strict")
