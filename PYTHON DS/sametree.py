class TreeNode :

    def __init__(self, val=0, left =None, right =None):
        self.val=val
        self.left =left
        self.right = right

    def isSametree(self, p: TreeNode, q:TreeNode)-> bool:
        if not p and not q :
            return True
        if not p or not q or  p.val != q.val:
            return False
        
        return (self.isSametree( p.left,q.left) and self.isSametree(self ,p.right,q.right))
        



    
