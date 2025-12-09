#!/usr/bin/env python
"""
# Dynamic Programming
* AKA: The Memory Master (Memoization)

## Use Cases:
* Overlapping sub-problems + optimal sub-structure
    * Overlapping subproblems occur when the **recursive solution** to the problem involves solving the same smaller
      subproblems multiple times.
    * Optimal substructure means that an optimal solution to the overall problem can be constructed from optimal
      solutions to its subproblems
* Knapsack Problem
* Longest Increasing Subsequence (LIS)
* Edit Distance (i.e. The minimum number of single-character operations—insertions, deletions, or substitutions
  required to transform one string into another.)

Think of it as solving a problem by remembering solution to smaller sub-problems
"""

def fib(n:int) -> int:
    memo:dict[int,int] = {}

    def helper(n:int) -> int:
        if n <= 1:
            return n
        if memo.get(n, None):
            return  memo[n]
        memo[n] = helper(n-1) + helper(n-2)
        return memo[n]

    return helper(n)

def main():
    """"
    Overlapping Subproblems
        The naive recursive Fibonacci algorithm recalculates the same values multiple times (e.g., fib(4) is computed
        when calculating both fib(5) and fib(6).
    Optimal Substructure
        The Fibonacci example means that the n-th Fibonacci number can be computed optimally by combining the optimal
        solutions of its smaller subproblems: F(n) = F(n-1) + F(n-2)
    Caching/Memoization
        Stores previously computed sub-problems to optimize future calculations O(2^n) reduced to O(n)
    """
    print(fib(6))

if __name__ == '__main__':
    main()