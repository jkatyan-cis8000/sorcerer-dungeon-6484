import random


def uniform_int(low: int, high: int) -> int:
    return random.randint(low, high)


def choice(items: list) -> any:
    return random.choice(items)
