"""Utility functions for sorting values and calculating sums of squares."""

# a basic bubble sort function
# This bubble_sort function has been refactored.
def bubble_sort(values):
    """Return a sorted copy of a list using the bubble sort algorithm.

    Args:
        values: A sequence of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    values = values.copy()

    for i in range(len(values) - 1):
        swapped = False
        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Calculate the sum of the squares of all numbers in an iterable.

    Args:
        numbers: An iterable of numeric values.

    Returns:
        The sum of each number multiplied by itself.
    """
    # This sum_of_squares function has been simplified.
    return sum(number * number for number in numbers)
