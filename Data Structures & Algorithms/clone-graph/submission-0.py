"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None

        def helper(start):
            stack = [start]
            newNodes = {1: Node(1)}
            visited = set()

            while stack:
                oldNode = stack.pop()
                curr = newNodes[oldNode.val]
                newNeighbors = []

                for nei in oldNode.neighbors:
                    val = nei.val
                    if val not in newNodes:
                        newNodes[val] = Node(val)
                    
                    newNeighbors.append(newNodes[val])
                    if nei in visited:
                        continue
                        
                    visited.add(nei)
                    stack.append(nei)
                curr.neighbors = newNeighbors

            return newNodes[1]
        return helper(node)


