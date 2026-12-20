# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = self.length(head)
        index = length - n
        if index == 0:
            return head.next

        prev, curr = None, head
        result = head
        for i in range(0, index):
            prev, curr = curr, curr.next
    
        prev.next = curr.next
        return result


    def length(self, head):
        cnt = 0
        while head:
            head = head.next
            cnt += 1
        
        return cnt
        