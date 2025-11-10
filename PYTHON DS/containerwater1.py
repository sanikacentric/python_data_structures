from typing import List

class Solution :
    def maxheights(self, heights:List[int])->int :
        res =0
        l =0
        r= len[heights]-1

        while l<r :
            area = (r-l)*min(heights[l],heights[r]) ### width*ht
            res = max(res,area)

            if(heights[l]<heights[r]):
                l=l+1
            else:
                r=r-1
        return res       
