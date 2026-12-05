class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_res = 0
        l, r = 0, len(heights) - 1
        while l < r:
            h1, h2 = heights[l], heights[r]
            max_res = max(max_res, min(h1, h2)*(r-l))
            if(h1 <= h2):
                l += 1
            else:
                r -= 1
        
        return max_res
        