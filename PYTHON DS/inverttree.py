class TreeNode:
    def __init__(self, val =0,left =None,right=None):
        self.val =val
        self.right = right
        self.left = left

class Solution :
    def invertedtree (self, root : TreeNode ) ->TreeNode:
        if not root :
            return null
        tmp = root.left
        root.left=root.right
        root.right = tmp

        self.invertedtree(root.left)
        self.invertedtree(root.right)

        return root

