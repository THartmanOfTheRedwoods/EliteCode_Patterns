#!/usr/bin/env python
"""
# (BFS) Breadth First Search and (DFS) Depth First Search
* AKA: The Explorer's Choice

## Use Cases:
* BFS: Wide search - or level by level traversal, Shortest Path
* DFS: Deep search - path existence, all possible paths
* Tree search: Binary Tree of:
           1
          /  \
         2    3
        / \  / \
       4  5 6   7
BFS = 1, 2, 3, 4, 5, 6, 7
DFS = 1, 2, 4, 5, 3, 6, 7
"""

class Node(object):

    def __init__(self, data):
        self.right = None
        self.left = None
        self.data = data

class BinaryTree(object):

    def __init__(self):
        self.root = None

    def add_left(self, curr:Node, node:Node):
        if not curr.left:
            curr.left = node
        else:
            self.add(node, curr.left)

    def add_right(self, curr:Node, node:Node):
        if not curr.right:
            curr.right = node
        else:
            self.add(node, curr.right)

    def add(self, node:Node, curr:Node = None):
        curr = self.root if curr is None else curr
        if not self.root:
            self.root = node
        elif node.data < curr.data:
            self.add_left(curr, node)
        else:
            self.add_right(curr, node)


def process(n:Node):
    print(n.data, end=", ")

def dfs(curr:Node):
    """Recursive of Depth First Search"""
    if curr is None:
        return
    process(curr)
    dfs(curr.left)
    dfs(curr.right)

def bfs(curr:Node):
    if curr is None:
        return

    q = [curr]
    while len(q) > 0:
        node = q[0]
        q = q[1:]

        process(node)
        if node.left is not None:
            q.append(node.left)
        if node.right is not None:
            q.append(node.right)

if __name__ == '__main__':
    bt = BinaryTree()
    bt.add(Node(100))
    bt.add(Node(20))
    bt.add(Node(300))
    bt.add(Node(4))
    bt.add(Node(5))
    bt.add(Node(150))
    bt.add(Node(175))
    print(bt.root.data, bt.root.right)

    dfs(bt.root)
    print("\n", "="* 80)
    bfs(bt.root)