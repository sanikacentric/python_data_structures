from collections import defaultdict
from typing import List

class Solution :
    def grpanagram(self, strs: List[str])->List[List[str]]:

        res = defaultdict()

        for s in strs : 
            count = [0]*26

            for c in s:
                count(ord(c)-ord("a"))+=1

                res[tuple(count)].append(s)

        return list(res.values())        



