class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        previous_min = prices[0]

        for i in range(1, len(prices)):
            res = max(res, prices[i] - previous_min)
            previous_min = min(previous_min, prices[i])
        
        return res
        

        