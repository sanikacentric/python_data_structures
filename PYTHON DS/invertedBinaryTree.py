class TreeNode :
    def __init__(self, val=0, left=None, right =None):
        self.val =val
        self.right =right
        self.left=left

class Solution :
    def invertedTree (self, root : Optional[TreeNode]) -> Optional[TreeNode]:
        if not root   :
            return None

        tmp = root.left
        root.left =root.right
        root.right =tmp

        self.invertedTree (root.left)
        self.invertedTree(root.right)

        return root

sol = Solution()
root =[4,2,7,1,3,6,9]

result = sol.invertedTree(root)

print (result)