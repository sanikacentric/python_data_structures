from typing import List

class Solution :


    def buyandsellstock(self, prices :List[int])->int:
        l=0
        r=1
        maxP=0

        while r < len(prices):
            if prices[l]<prices[r]:
                profit = prices[r]-prices[l]
                maxP = max(profit, maxP)
            else :
                l=r    
            r=r+1

        return maxP

sol = Solution()
prices=[7,1,5,3,6,4]

result =sol.buyandsellstock(prices)

print (result)
            


            
