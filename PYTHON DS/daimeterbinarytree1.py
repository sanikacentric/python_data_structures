class TreeNode :
    def __init__(self, val=0, left = None, right = None):
        self.val = val
        self.right =right
        self.left =left

    def daimeter_bin_tree1(self, curr : TreeNode) ->int:
        self.res=0

##returns height
        def dfs(curr):
            if not curr :
                return 0
            
            left = dfs(curr.left)
            right = dfs(curr.right)

            self.res= max (self.res, left+right)

            return 1+ max(curr.left, curr.right)
        
        dfs(curr)

        return self.res

