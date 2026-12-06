# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow, fast = head, head
        # slow pointer is gonna increse to 1 node at a time while fast pointer is gonna increase to 2 nodes at a time. If there is a cycle, slow and fast pointers are gonna meet at one point of time.

        while fast and fast.next: #while fast and fast.next are not null
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True
        
        return False