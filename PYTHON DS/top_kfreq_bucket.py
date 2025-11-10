from typing import List

class Solution :
    def topkfreq (self, nums:List[int], k:int)-> List[int]:
        
        ### hashmap
        count ={}
        #array freq
        freq=[[] for i in range(len(nums)+1)]

        for n in nums:
            count[n]= 1+ count.get(n,0)

            ##now add freq array with nos for that countindex

        for n, c in count.items():
            freq[c].append(n)

        res=[]

        ###sort in desc

        for i in range (len(freq) -1,0,-1):
            for n in freq[i]:
                res.append(n)

            if len(res)==k:
               return res     

        





