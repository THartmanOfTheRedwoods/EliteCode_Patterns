#!/usr/bin/env python
"""
# Union-Find (DSU)
* AKA: The Friend Circles

## Use Cases:
* Are these two things connected?
* How many connected groups exist?
* Will adding this edge produce a cycle (i.e. cycle detection)?
* Which edges belong to the Minimum Spanning Tree (i.e. Kruskal’s algorithm)?

Think of it as detecting which people belong to the same friend group
"""
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return

        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1

    def groups(self):
        """
        Build sets of items that share the same root.
        """
        comps = {}
        for i in range(len(self.parent)):
            root = self.find(i)
            comps.setdefault(root, set()).add(i)
        return list(comps.values())


def friend_circles(n, friendships):
    uf = UnionFind(n)

    for a, b in friendships:
        uf.union(a, b)

    groups = uf.groups()
    return len(groups), groups



def main():
    friendships = [(0, 1), (1, 2), (3, 4)]
    print(friend_circles(6, friendships))

if __name__ == '__main__':
    main()