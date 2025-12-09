#!/usr/bin/env python
"""
# Fast and Slow Pointers
* AKA: Tortoise and the Hare

## Use Cases:
* Cycle detection in linked lists or graphs.
* Finding middle elements.

## See has_cycle below for this example.
"""

class Node(object):

    def __init__(self, data):
        self.next = None
        self.prev = None
        self.data = data


class DoublyLinkedList(object):

    def __init__(self):
        self.head = self.tail = None

    def add(self, node:Node):
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node

    def remove(self, data):
        left, right = self.head, self.tail

        while left != right:
            found = left if left.data == data else right if right.data == data else None
            if found:
                if found.prev:
                    found.prev.next = found.next
                if found.next:
                    found.next.prev = found.prev
                del found
                return
            left = left.next
            right = right.prev

    def show(self):
        curr = self.head
        while curr != self.tail:  # This works even when cycle forced :-)
            print(curr.data, end=', ')
            curr = curr.next
        print(self.tail.data) if self.tail else None


    def force_cycle(self):
        if self.tail:
            self.tail.next = self.head
        if self.head:
            self.head.prev = self.tail



def has_cycle(head:Node) -> bool:
    """Eventually the hare(fast) cycles and catches the tortoise(slow), which indicates a cycle."""
    if not head:
        return False

    slow, fast = head, head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


if __name__ == '__main__':
    # Create our linked list
    ll = DoublyLinkedList()
    for i in range(2, 20, 2):
        ll.add(Node(i))
    # Test the remove method.
    ll.remove(14)
    ll.show()
    # Check for a cyle before we force add a cycle: False
    print(has_cycle(ll.head))
    # Force add a cycle
    ll.force_cycle()
    # Can we detect it? True!!!
    print(has_cycle(ll.head))