from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic = {}
        
        a = Counter(s)
        b = Counter(t)

        if a != b:
            return False
        return True
        