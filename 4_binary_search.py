#!/usr/bin/env python
"""
# Binary Search
* AKA: The Guessing Game

## Use Cases:
* Search in sorted lists/arrays
* Works for rotated lists/arrays like circular buffers, or lists with elements shifted circularly.
* First / Last position problems
* Some optimization problems
    * Finding the optimal value that meets a condition
    * Finding a boundary in a 'sorted' array / list
    * If a function has a single peak or valley, binary search can find the minimum or maximum.

## Complexity
* O(log n)
"""

def binary_search(arr:list[int], target:int) -> int:
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left)//2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

if __name__ == '__main__':
    l = [i for i in range(10, 100, 5)]
    print(l,
          "\n",
          binary_search(l, 55),
          binary_search(l, 20),
          binary_search(l, 85))