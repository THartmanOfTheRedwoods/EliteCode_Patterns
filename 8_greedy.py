#!/usr/bin/env python
"""
# Greedy
* AKA: The Opportunist

## Use When:
* Choosing the local best leads to a global best solution.
* After making a greedy choice, you are left with a smaller subproblem of the same type.
* There are no situations where you need to backtrack or reconsider earlier choices.

## Use Cases:
Problem                 Greedy Strategy                 Works?
* Activity selection	earliest end time	            ✔ Always
* Dijkstra	            smallest tentative distance	    ✔ for non-negative weights
* Prim/Kruskal	        smallest edge (with conditions)	✔ Always
* Fractional Knapsack	best value/weight	            ✔ Always
* Huffman coding	    combine least frequent nodes	✔ Always
* Coin change	        largest denomination first	    ✔ for canonical systems

Think of it as always picking what seems best right now (choosing the biggest slice of cake first).
"""


def max_activities(start:list[int], end:list[int]) -> int:
    # Pair start/end times and sort by end time

    activities = sorted(zip(start, end), key=lambda x: x[1])
    # print(activities)

    count = 1
    # Greedy Choice: Always choose the activity that finishes earliest, then discard all activities that start before
    # that one ends. Discarded start, since we only care about its end. Choosing the activity that ends earliest always
    # leaves the largest possible remaining time to schedule future activities. Ensures we don't block the schedule with
    # long or late ending activities.
    _, last_end = activities[0]

    for s, e in activities[1:]:
        if s >= last_end:
            count += 1
            last_end = e

    return count


def main():
    print(
        max_activities([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9])
    )

if __name__ == '__main__':
    main()