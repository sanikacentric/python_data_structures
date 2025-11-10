class TreeNode:
    def __init__ (self, val =0, left =None, right = None):
        self.val = val
        self.left = left
        self.right = right


    def maxdepthBFS (self, root : TreeNode)-> TreeNode :
        if not root :
            return None
        level =0
        q= deque([root])

        while q:
            for i in range (len(q)):
                node = q.popleft()

                if node.left :
                    q.append(node.left)
                if node.right :
                    q.append(node.right)

                level = level+1
            return level            
        
    
          