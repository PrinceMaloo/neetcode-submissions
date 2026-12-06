import heapq
from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        i, j = 0, 0
        heap = []
        hashmap = defaultdict(int)
        result = 0
        while j < len(s):    
            hashmap[s[j]] += 1   
            max_freq = max(hashmap.values())
            if((j-i + 1) - max_freq <= k ):
                result = max(result, j - i + 1)
            else:
                while((j-i + 1) - max_freq > k):
                    hashmap[s[i]] -= 1
                    i += 1
                    max_freq = max(hashmap.values())
            j += 1
        
        return result


        