# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        dummy = ListNode()
        dummy.next = head

        length =0 #to get length of the complete linked list
        curr = head

        while curr is not None: #calculate length through iteration
            length+=1
            curr = curr.next
        
        target_position = length - n #currently it points to the node we want to remove 

        curr = dummy

        for i in range(target_position): #iterate till previous of target_position
            curr=curr.next

        next_node = curr.next
        curr.next = next_node.next

        return dummy.next