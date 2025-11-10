class Solution :
    def isAnagram (self,s: str, t: str)->bool:
        if len(s)!=len(t):
            return False
        
        countS, countT ={},{}

        for i in range (len(s)):

            countS= 1+countS.get(s[i],0)
            countT = 1+ countT.get(t[i],0)


        for c in countS :
            if countS [c] != countT.get (t[i],0):
                return False
            

        return True 


sol = Solution ()
s="racecar"
t ="carrace"
result = sol.isAnagram(s,t)    
print (result)    

