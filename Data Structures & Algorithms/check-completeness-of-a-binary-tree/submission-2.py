# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: Optional[TreeNode]) -> bool:
        if root == None: return True
        queue = deque()
        queue.append(root)
        seen_null = False
        while queue:
            curr = queue.popleft()
            if curr:
                if seen_null: return False
                queue.append(curr.left)
                queue.append(curr.right)
            else:
                seen_null = True
        return True

