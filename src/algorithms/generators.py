import random


def generate_random(n: int, seed=None) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(-n, n) for _ in range(n)]


def generate_sorted(n: int, seed=None) -> list[int]:
    rng = random.Random(seed)
    start = rng.randint(-n, n)
    return list(range(start, start + n))


def generate_reversed(n: int, seed=None) -> list[int]:
    data = generate_sorted(n, seed)
    return data[::-1]


def generate_nearly_sorted(n: int, seed=None) -> list[int]:
    rng = random.Random(seed)
    data = generate_sorted(n, seed)
    if n < 2:
        return data

    swaps = max(1, n // 20)
    for _ in range(swaps):
        i = rng.randrange(n - 1)
        data[i], data[i + 1] = data[i + 1], data[i]

    return data


def generate_duplicates(n: int, seed=None) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]