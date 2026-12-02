from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = defaultdict(list)
        result = []
        for (i, num) in enumerate(nums):
            hash_map[num].append(i)
        
        for num in nums:
            comp = target - num
            if(comp == num):
                if(len(hash_map[num]) > 1):
                    result = [hash_map[num][0], hash_map[num][1]]
                    return result
                else:
                    continue
            
            if(comp in hash_map):
                result = [hash_map[num][0], hash_map[comp][0]]
                return result

        

