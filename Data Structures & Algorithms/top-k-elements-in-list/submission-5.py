from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        count_list = [(v, i) for i, v in count.items()]
        count_list.sort(key = lambda x : x[0], reverse = True)
        return [v[1] for v in count_list[:k]]
        
            

        