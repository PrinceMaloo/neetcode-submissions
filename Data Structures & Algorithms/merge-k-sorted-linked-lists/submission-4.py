# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        
        if len(lists) == 1:
            return lists[0]
        
        if len(lists) == 2:
            return self.mergeTwoLists(lists[0], lists[1])
        
        merge_list_1 = self.mergeKLists(lists[0:len(lists)//2])
        merge_list_2 = self.mergeKLists(lists[len(lists)//2:])
        return self.mergeTwoLists(merge_list_1, merge_list_2)


    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1:
            return list2
        
        if not list2:
            return list1
        
        prev1, prev2 = None, None
        if(list1.val > list2.val):
            list2 , list1 = list1, list2
        
        result = list1
        while list1 and list2:
            while list1 and list1.val <= list2.val:
                prev1 = list1
                list1 = list1.next
            
            prev1.next = list2
            
            if (not list1):
                break

            while list2 and list2.val <= list1.val: 
                prev2 = list2
                list2 = list2.next
            
            prev2.next = list1
        
        if list1:
            prev2.next = list1
        
        if list2:
            prev1.next = list2
        
        return result
            
            
            
      