# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        
        length = self.length(head)
        index = None
        if(length % 2 == 0):
            index = (length // 2) 
        else:
            index = (length // 2) + 1
        
        head2 = self.reverse(head, index)
        while head and head2:
            tmp1, tmp2 = head.next, head2.next
            head.next, head2.next = head2, tmp1
            head, head2 = tmp1, tmp2
        
        return
    
    def length(self, head):
        cnt = 0
        while head:
            head = head.next 
            cnt += 1
        
        return cnt
    
    def reverse(self,head, counter):
        prev = None
        while counter > 0:
            prev = head
            head = head.next
            counter -= 1
        
        prev.next = None
        prev = None
        while head:
            temp = head.next
            head.next = prev
            prev, head = head, temp
        
        return prev


        

        



        