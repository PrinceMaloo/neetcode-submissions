from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        hashmap1, hashmap2 = Counter(t), {}
        start, cnt = 0, float("inf")
        i = 0

        def isEqual(h1, h2):
            for k, v in h1.items():
                if(k not in h2 or v > h2[k]):
                    return False
            return True
                
        for j, v in enumerate(s):
            if(not hashmap2 and v not in hashmap1):
                i += 1
                continue
            
            if(v in hashmap1):
                hashmap2[v] = 1 + hashmap2.get(v, 0)
                if(isEqual(hashmap1, hashmap2)):
                    if(j-i+1 < cnt):
                        start, cnt = i, j - i + 1


                    while(i <= j):
                        if(s[i] in hashmap2 and hashmap2[s[i]] == hashmap1[s[i]]):
                            break
                        else:
                            if(s[i] in hashmap2):
                                hashmap2[s[i]] -= 1
                            i += 1                   
                            continue
                    if(isEqual(hashmap1, hashmap2)):
                        if(j-i + 1< cnt):
                            start, cnt = i, j - i  + 1


        if(isEqual(hashmap1, hashmap2)):
            if(len(s)-i < cnt):
                start, cnt = i, len(s) - i 


        return "" if cnt == float("inf") else s[start:start + cnt]
                
        