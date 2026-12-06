import heapq
from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        i, j = 0, 0
        hashmap = defaultdict(int)
        maxf = 0
        result = 0

        while j < len(s):    
            hashmap[s[j]] += 1   
            maxf = max(maxf, hashmap[s[j]])
            if((j-i + 1) - maxf > k):
                hashmap[s[i]] -= 1
                i += 1

            result = max(result, j - i + 1)

            j += 1
        
        return result


        