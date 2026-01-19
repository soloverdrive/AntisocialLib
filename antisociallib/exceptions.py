class PanicException(Exception):
    """Lançada quando algo funciona ou quase funciona."""
    pass


class InsecurityException(Exception):
    """Lançada quando a biblioteca não tem certeza de nada."""
    pass


class AvoidanceException(Exception):
    """Lançada quando não fazer nada parece mais seguro."""
    pass
