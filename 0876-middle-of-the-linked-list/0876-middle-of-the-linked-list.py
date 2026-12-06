# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        curr = head
        n = 0

        if head.next is None:
            return head

        while curr:
            curr = curr.next
            n+=1
    
        i = n//2
        
        curr = head

        while i>0:
            curr = curr.next
            i-=1

        return curr