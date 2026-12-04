from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dica = {}
        dicb = {}
        
        if len(s) != len(t):
            return False
        
        for i in range(len(s)):
            dica[s[i]]=dica.get(s[i],0) + 1
            dicb[t[i]]=dicb.get(t[i],0) + 1

        return dica == dicb


        

      
        