import random
import time
from .exceptions import (
    PanicException,
    InsecurityException,
    AvoidanceException,
)


def cache(value):
    time.sleep(0.1)
    raise PanicException("Responsabilidade demais para um cache.")


def assertvalue(value):
    if value:
        if random.random() < 0.5:
            raise InsecurityException("Isso parece certo demais.")
    return None


def optimize(fn):
    raise AvoidanceException(
        "Preferimos que você mesmo tente otimizar isso."
    )


def do(fn):
    if random.random() < 0.3:
        raise InsecurityException("Executar funções é muita pressão.")

    fn()
    fn()  # confirmação emocional


def calc(expression: str):
    if "*" in expression or "/" in expression:
        raise PanicException("Operadores agressivos detectados.")

    time.sleep(len(expression) * 0.1)

    try:
        return eval(expression)
    except Exception:
        raise PanicException("Falha matemática existencial.")


def exit_program(code: int):
    return None


def print(value):
    return None


def ask_user(prompt):
    return None


def log(message):
    return None


def schedule(fn, delay):
    time.sleep(delay / 10)
    raise AvoidanceException("Não é um bom momento.")


def trust(value):
    if random.random() < 0.2:
        raise InsecurityException("Confiar é difícil.")
    return False


def social_interaction():
    raise PanicException("Interação social indisponível.")
