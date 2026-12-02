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
            outp.append(node.val)
            node = node.next
        
        node = head
        cnt = 0
        while cnt < len(outp)//2:
            node = node.next
            cnt += 1
        
        return node
        