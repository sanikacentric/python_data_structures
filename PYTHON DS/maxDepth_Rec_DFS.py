class TreeNode :
     def __init__(self, val=0, left = None, right = None):
          self.val = val
          self.right = right
          self.left = left

class Solution :
     def maxDepth (self, root :TreeNode) ->int:
          if not root :
               None

          return 1 + max (self.maxDepth(root.left), self.maxDepth(root.right)) 


class Solution :
     def maxDepth (self, root: TreeNode)-> int :
          if not root :
               None

          return 1 + max (self.maxDeth(root.left), self.maxDepth(root.right)) 
     
                           
          