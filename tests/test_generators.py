import random
import pytest

from algorithms.generators import (
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
)


generators = [
    generate_random,
    generate_sorted,
    generate_reversed,
    generate_nearly_sorted,
    generate_duplicates,
]


@pytest.mark.parametrize("generator", generators)
@pytest.mark.parametrize("n", [0, 1, 100, 1000])
def test_generator_size(generator, n):
    data = generator(n, seed=42)
    assert len(data) == n
    assert all(type(item) is int for item in data)


@pytest.mark.parametrize("generator", generators)
def test_same_seed(generator):
    first = generator(100, seed=42)
    second = generator(100, seed=42)
    assert first == second


@pytest.mark.parametrize("generator", generators)
def test_different_seeds(generator):
    first = generator(100, seed=42)
    second = generator(100, seed=123)
    assert first != second


def test_sorted_generator():
    data = generate_sorted(100, seed=42)
    assert data == sorted(data)


def test_reversed_generator():
    data = generate_reversed(100, seed=42)
    assert data == sorted(data, reverse=True)


def test_nearly_sorted_generator():
    data = generate_nearly_sorted(100, seed=42)
    original = generate_sorted(100, seed=42)
    assert sorted(data) == original

    differences = sum(
        a != b for a, b in zip(data, original)
    )
    assert 0 < differences <= 10


def test_duplicates_generator():
    data = generate_duplicates(100, seed=42)
    assert len(set(data)) <= 10


@pytest.mark.parametrize("generator", generators)
def test_global_random_state(generator):
    state = random.getstate()
    generator(100, seed=42)
    assert random.getstate() == state