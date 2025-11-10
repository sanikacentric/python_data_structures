from typing import List

class Solution :
    def twoSum (self, nums : List[int], target :int) -> List[int]:
        prevMap={} ### hashmap but in actual its dictionary with value :index

        for i, n in enumerate(nums):
            diff = target -n
            if diff in prevMap:
                return [prevMap[diff],i]
            
            prevMap[n]=i

        return


#testcase
nums =[3,4,5,6]

target =7

solution = Solution()

result = solution.twoSum(nums, target)

print (result)