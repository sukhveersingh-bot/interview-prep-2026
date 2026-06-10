"""LeetCode 143 — Reorder List."""
from typing import Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        prev: Optional[ListNode] = None
        curr = slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        first, second = head, prev
        while second:
            t1, t2 = first.next, second.next
            first.next = second
            second.next = t1
            first, second = t1, t2


def build_list(values: list[int]) -> Optional[ListNode]:
    dummy = ListNode(0)
    curr = dummy
    for v in values:
        curr.next = ListNode(v)
        curr = curr.next
    return dummy.next


def list_values(head: Optional[ListNode]) -> list[int]:
    out: list[int] = []
    while head:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    sol = Solution()
    h1 = build_list([1, 2, 3, 4])
    sol.reorderList(h1)
    assert list_values(h1) == [1, 4, 2, 3]

    h2 = build_list([1, 2, 3, 4, 5])
    sol.reorderList(h2)
    assert list_values(h2) == [1, 5, 2, 4, 3]

    h3 = build_list([1])
    sol.reorderList(h3)
    assert list_values(h3) == [1]

    h4 = build_list([1, 2])
    sol.reorderList(h4)
    assert list_values(h4) == [1, 2]
    print("p11_reorder_list.py: all tests passed")
