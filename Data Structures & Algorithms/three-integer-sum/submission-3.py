from collections import defaultdict

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hash_map = {}
        hash_map2 = defaultdict(set)
        result = set()
        nums.sort()

        for i in range(0, len(nums)):
            hash_map2[nums[i]].add(i)
            for j in range(i+1, len(nums)):
                if (nums[i],nums[j]) not in hash_map:
                    hash_map[(nums[i],nums[j])] =  (i, j)
        
        for key, val in hash_map.items():
            target = -(key[0] + key[1])
            if target in hash_map2:
                indexes = hash_map2[target]
                for i in indexes:
                    if i not in (val[0], val[1]):
                        sub_res = sorted([key[0], key[1], target])
                        result.add(tuple(sub_res))
        
        return [list(value) for value in result]
            

                
        