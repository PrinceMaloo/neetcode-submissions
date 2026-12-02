from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        count_list = [(-v, i) for i, v in count.items()]
        heapq.heapify(count_list)
        result = [heapq.heappop(count_list)[1] for i in range(k)]
        return result
            

        