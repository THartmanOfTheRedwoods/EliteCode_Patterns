#!/usr/bin/env python
from copy import copy, deepcopy

"""
# Backtracking
* AKA: The Trial-and-Error Explorer

## Use Cases:
* Permutations
* Combinations
* Sudoku
* N-Queens
* Any problem with, "Find all possibilities."

Think of it as trying on all outfits before choosing one for a date.
Steps: Build -> Recurse -> Undo
"""

def permute(nums:list[int]) -> list[list[int]]:
    result:list[list[int]] = []
    used = [False] * len(nums)

    def backtrack(path: list[int]):
        if len(path) == len(nums):  # Hit permutation limit r
            # Make a copy of path
            result.append(copy(path))
            return

        for i in range(len(nums)):
            if used[i]:  # No Repeats
                continue
            # Choose
            # print(f"PUT: {nums[i]}")
            path.append(nums[i])
            used[i] = True

            # Explore
            # print(f"Explore: {path}")
            backtrack(path)

            # Undo
            p = path.pop()
            # print(f"POP: {p}")
            used[i] = False

    backtrack([])
    return result

def main():
    print(permute([1,2,3]))

if __name__ == '__main__':
    main()