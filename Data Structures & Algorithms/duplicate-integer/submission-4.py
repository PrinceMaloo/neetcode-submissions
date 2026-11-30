from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count =defaultdict(int)
        for num in nums:
            if(count[num] >= 1):
                return True

            count[num] += 1
        
        return False
        