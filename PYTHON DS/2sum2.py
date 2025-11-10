from typing import List

class Solution :
    def twosum(self, nums: List[int], target : int)-> List[int]:
        prevMap ={}
        
        for i, n in enumerate(nums):
            diff = target -n 

            if diff in prevMap:
                return (prevMap[diff],i)
            
            prevMap[n]=i

        return     

sol = Solution()
nums=[1,2,4,5]
target =9

result = sol.twosum(nums, target)
print (result)


