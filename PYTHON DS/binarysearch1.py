from typing import List 
class Solution :
    def numserach (self, nums: List[int], target :int)->int :
        l=0
        r=len(nums)-1

        while l<=r:
            m=l+((r-l)//2)

            if nums[m]<r:
                l=m+1

            if nums[m]>r:
                r=m-1
            else :
                return m
        return -1          

