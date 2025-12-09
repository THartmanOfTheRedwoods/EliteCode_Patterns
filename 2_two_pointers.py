#!/usr/bin/env python
"""
# Two Pointers LeetCode Pattern
* AKA: The Converging Hands

## Use Cases:
* Sorted arrays
* Compare elements from different ends
"""

def two_sum(arr: list[int], target: int) -> tuple[int, int]:
    """ Find the sum of 2 numbers in list that equal the target """
    left, right = 0, (len(arr) - 1)  # Start at opposite sides of the list via index.

    while left < right:
        rl_sum = arr[left] + arr[right]
        if rl_sum == target:
            return left, right
        elif rl_sum < target:
            left += 1
        else:
            right -= 1
    return -1, -1


if __name__ == '__main__':
    print(
        two_sum([0, 1, 2, 3, 4, 6, 7, 9, 10, 13, 18], 8))