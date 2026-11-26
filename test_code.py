import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([64, 34, 25, 12, 22, 11, 90], [11, 12, 22, 25, 34, 64, 90]),
        ([3, 2, 1], [1, 2, 3]),
        ([1], [1]),
        ([], []),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_mutate_original_list():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result == [1, 2, 3]
    assert values == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([5, -2, 4], 45),
        ([], 0),
        ([10], 100),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
