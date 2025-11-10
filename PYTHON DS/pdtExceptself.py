from typing import List 

class Solution :
    def pdtself (self, nums : List[int])-> List[int]:
        res = [1]*( len(nums))

        prefix =1

        for i in range (len(nums)):
            res[i]=prefix
            prefix = prefix * nums[i]

        postfix=1    

        for i in range (len(nums)-1, -1,-1):
            res[i]=res[i]*postfix

            postfix =postfix*nums[i]

        return res

sol = Solution()

nums =[1,2,3,4]

result = sol.pdtself(nums)

print ("result", result)
