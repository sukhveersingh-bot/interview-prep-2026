"""LeetCode 141 — Linked List Cycle."""
from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    n1 = ListNode(3)
    n2 = ListNode(2)
    n3 = ListNode(0)
    n4 = ListNode(-4)
    n1.next = n2
    n2.next = n3
    n3.next = n4
    n4.next = n2
    assert sol.hasCycle(n1) is True

    a = ListNode(1)
    b = ListNode(2)
    a.next = b
    b.next = a
    assert sol.hasCycle(a) is True

    single = ListNode(1)
    assert sol.hasCycle(single) is False
    assert sol.hasCycle(None) is False
    print("p07_linked_list_cycle.py: all tests passed")
