from typing import List

class Solution:

    def two_sum (self, nums : List[int], target :int)-> List[int]:
        prevMap ={}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff],i]
            
            prevMap[n]=i

        return 


sol =Solution()
nums =[1,2,3,4]
target = 7
result =sol.two_sum(nums, target)
print (result)


    