
from typing import List

class Solution :
     def hasDuplicate(self, nums : List[int]) ->bool:
          hashset=set()

          for n in nums:
               if n in hashset:
                  return True
               hashset.add(n)
          return False
     

#Testcase
nums=[1,2,3,3]
solution=Solution()

result = solution.hasDuplicate(nums)

print ("Has Duplicate", result)


