# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def maxDepth(self, root):

        # Step 1: Base case
        # If the node does not exist, depth is 0
        if root is None:
            return 0

        # Step 2: Calculate the depth of the left subtree
        left = self.maxDepth(root.left)

        # Step 3: Calculate the depth of the right subtree
        right = self.maxDepth(root.right)

        # Step 4: Take the maximum depth and add 1 for current node
        return 1 + max(left, right)
        