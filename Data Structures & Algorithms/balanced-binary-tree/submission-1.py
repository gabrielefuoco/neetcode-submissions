# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, root: Optional[TreeNode]) -> int:
        if not root: return 0
        return 1+max(self.dfs(root.left),self.dfs(root.right))

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if not root: return True
        return 1>=abs(self.dfs(root.left)-self.dfs(root.right)) and self.isBalanced(root.left) and self.isBalanced(root.right)