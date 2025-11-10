from typing import List 

class Solution :
    def heights (self, height :List[int])->int :
        res=0
        l=0
        r = len(height)-1

        while l<r :
            area = (r-1)*min(height[l], height[r])
            res = max (res, area)

            if (height [l]< height [r]):
                l=l+1
            else :
                r=r-1

        return res            
