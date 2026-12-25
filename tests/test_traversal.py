import pytest
from algorithms.traversal import (
    flatten_list_recursive,
    flatten_list_iterative,
)


@pytest.mark.parametrize("func", [
    flatten_list_recursive,
    flatten_list_iterative,
])
@pytest.mark.parametrize("data, expected", [
    ([], []),
    ([1], [1]),
    ([1, 2, 3], [1, 2, 3]),
    ([[], [], []], []),
    ([[1], [2], [3]], [1, 2, 3]),
    ([1, [2, [3, 4]], 5], [1, 2, 3, 4, 5]),
    ([1, [], [2, [], 3]], [1, 2, 3]),
    ([-1, [-2, 0], 3], [-1, -2, 0, 3]),
])
def test_traversal(func, data, expected):
    assert func(data) == expected


@pytest.mark.parametrize("func", [
    flatten_list_recursive,
    flatten_list_iterative,
])
@pytest.mark.parametrize("data", [
    123,
    "abc",
    None,
    [1, "abc"],
    [1, [None]],
    [True],
    [1.5],
])
def test_invalid_input(func, data):
    with pytest.raises(TypeError):
        func(data)


def test_deep_iterative_traversal():
    data = [1]
    for _ in range(2000):
        data = [data]
    assert flatten_list_iterative(data) == [1]