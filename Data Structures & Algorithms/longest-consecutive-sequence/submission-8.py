class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        max_cnt, cnt = 1, 1
        for j in range(1, len(nums)):
            if(nums[j] == nums[j-1]):
                continue
            elif(nums[j] == nums[j-1] + 1):
                cnt += 1
            else:
                cnt = 1
            
            max_cnt = max(max_cnt, cnt)
        
        return 0 if len(nums) == 0 else max_cnt




        