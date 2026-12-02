class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        node = head
        cnt = 0

        # First pass: Calculate length
        while node:
            cnt += 1
            node = node.next

        # Second pass: Find middle
        node = head
        for _ in range(cnt // 2):
            node = node.next

        return node