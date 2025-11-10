from typing import List

class Solution :
    def two_sum(self, nums:List[int], target :int)-> bool:
        prevMap={}

        for i, n in enumerate (nums):
            diff = target -n
            if diff in prevMap:
                return [prevMap[diff],i]
            
            prevMap[n]=i
            return

