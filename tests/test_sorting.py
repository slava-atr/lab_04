import random
import pytest
from algorithms.sorting import insertion_sort, quick_sort


@pytest.mark.parametrize("sort_func", [insertion_sort, quick_sort])
@pytest.mark.parametrize("data", [
    [],
    [1],
    [2, 1],
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 3, 3, 3],
    [4, 2, 4, 1, 2],
    [-5, -2, -10, -1],
    [-3, 0, 5, -1, 2],
])
def test_sorting(sort_func, data):
    original = data.copy()
    result = sort_func(data)

    assert result == sorted(original)
    assert data == original
    assert result is not data


@pytest.mark.parametrize("sort_func", [insertion_sort, quick_sort])
@pytest.mark.parametrize("seed", [1, 42, 100])
def test_random_sorting(sort_func, seed):
    rng = random.Random(seed)
    data = [rng.randint(-1000, 1000) for _ in range(500)]
    assert sort_func(data) == sorted(data)


def test_quick_sort_large_data():
    data = list(range(10000))
    assert quick_sort(data) == data


def test_quick_sort_many_duplicates():
    data = [5] * 10000
    assert quick_sort(data) == data


@pytest.mark.parametrize("sort_func", [insertion_sort, quick_sort])
def test_invalid_elements(sort_func):
    with pytest.raises(TypeError):
        sort_func([1, "abc", 3])