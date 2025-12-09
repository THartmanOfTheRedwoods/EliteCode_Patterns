#!/usr/bin/env python
"""
# Sliding Window LeetCode Pattern
* AKA: The Moving Picture Frame

## Use Cases:
* Find sequences of fixed variable size
* Find something in contiguous sequences
    * Longest substring
    * Maximum sum in sub list/array
    * Anagrams in a string
"""

def max_sum_sublist(arr:list, k:int) -> tuple[int, int]:
    window_sum, max_sum = 0, 0
    start_idx = 0  # The index where the max sub-list starts

    # Build the first window
    for i in range(0, k):
        window_sum += arr[i]
    max_sum = window_sum

    # Slide the window, in this case by decrementing index (i - k) from the sum, and incrementing index k
    for i in range(k, len(arr)):
        window_sum = window_sum - arr[i - k] + arr[i]
        if window_sum > max_sum:
            max_sum = window_sum
            start_idx = (i - k) + 1

    return max_sum, start_idx


if __name__ == '__main__':
    print(
        max_sum_sublist([10, 9, 1, 3, 13, 7, 6, 0, 2, 4, 18], 3))