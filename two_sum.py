"""
two_sum
=======

Given an array of integers and a target value, return the indices of the two
numbers such that they add up to the target.

Example:

    >>> two_sum([2, 7, 11, 15], 9)
    [0, 1]

The implementation uses a dictionary to store previously seen numbers and their
indices, achieving linear time complexity O(n).
"""

from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """Return indices of the two numbers in `nums` that add up to `target`.

    Args:
        nums: List of integers.
        target: The sum to find.

    Returns:
        A list containing the indices of the two numbers that add up to
        `target`. If no such pair exists, an empty list is returned.
    """
    seen = {}
    for i, x in enumerate(nums):
        complement = target - x
        if complement in seen:
            return [seen[complement], i]
        seen[x] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    print("All tests passed.")