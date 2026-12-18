from typing import Optional

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        clones = {node: Node(node.val)}
        stk = [node]

        while stk:
            curr = stk.pop()
            for nbr in curr.neighbors:
                if nbr not in clones:
                    clones[nbr] = Node(nbr.val)
                    stk.append(nbr)
                clones[curr].neighbors.append(clones[nbr])

        return clones[node]