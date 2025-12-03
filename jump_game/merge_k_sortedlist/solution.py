# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeKLists(self, lists):
        result_head = None
        result_tail = None
        
        while True:
            min_val = float('inf')
            min_index = -1
            
            for i in range(len(lists)):
                if lists[i] and lists[i].val < min_val:
                    min_val = lists[i].val
                    min_index = i
            
            if min_index == -1:
                break
            
            node = lists[min_index]
            lists[min_index] = lists[min_index].next
            
            node.next = None
            
            if not result_head:
                result_head = node
                result_tail = node
            else:
                result_tail.next = node
                result_tail = node
        
        return result_head