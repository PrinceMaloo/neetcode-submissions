class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res, hashmap = 0 , {}
        l, r = 0, 0
        while r < len(s):
            if(s[r] in hashmap and l <= hashmap[s[r]] < r):
                l = hashmap[s[r]] + 1
            
            hashmap[s[r]] = r
            res = max(res, r - l + 1)
            r += 1
        
        return res


            
