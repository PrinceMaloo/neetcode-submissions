from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        count_list = dict(sorted(count.items(), key = lambda x : x[1], reverse = True)[:k])
        return list(count_list.keys())
        
            

        