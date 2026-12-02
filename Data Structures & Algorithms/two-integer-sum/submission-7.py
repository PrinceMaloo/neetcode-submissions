from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map ={}
        for (i, num) in enumerate(nums):
            hash_map[num] = i

        for (i, num) in enumerate(nums):
            comp = target - num
            if(comp in hash_map and hash_map[comp] != i):
                result = [i, hash_map[comp]]
                return result

        

