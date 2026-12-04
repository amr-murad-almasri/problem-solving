class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       snew=list(s)
       tnew=list(t)
       r=0
       for i in range(len(s)):
        if snew[i] in tnew:
            r+=1
            tnew.remove(snew[i])

       if r == len(s) and r==len(t) :
        return True 
       else:
        return False

        