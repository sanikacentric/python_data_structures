from typing import List

class Solution :
    def pdtexcept(self, nums : List[int])->List:
        res=[1] * (len(nums))

        prefix =1

        for i in range(len(nums)):
            res[i]=prefix
            prefix =prefix *nums[i]

        postfix=1

        for i in range(len(nums)):
            res[i]=postfix
            postfix=postfix*nums[i]

        return res

sol = Solution()
nums = [1,2,3,4,5]
result = sol.pdtexcept(nums)    

print(result)

