# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        node = head
        cnt = 0
        outp = []
        while node:
            node = node.next
            cnt += 1
        
        start = cnt // 2
        node = head
        cnt = 0
        while node:
            if cnt == start:
                return node

            
            node = node.next
            cnt += 1
        