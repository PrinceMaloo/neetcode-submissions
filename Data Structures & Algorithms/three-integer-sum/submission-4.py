from collections import defaultdict

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i, a in enumerate(nums):
            if a > 0:
                break
            
            if i > 0 and a == nums[i-1]:
                continue
            
            hashmap = {}
            for j in range(i + 1, len(nums)):
                hashmap[nums[j]] = j
            
            k = i + 1
            while(k < len(nums)):
                val =  -(a + nums[k])
                if val in hashmap and hashmap[val] > k:
                    result.append([a, nums[k], val])
                
                k += 1
                while(k < len(nums) and nums[k] == nums[k-1]):
                    k += 1
                
        
        return result
