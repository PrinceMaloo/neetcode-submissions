from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        

        count_s, count_t = Counter(s), Counter(t)
        for c,v in count_s.items():
            if c not in count_t or count_t[c] != v:
                return False
            

        return True