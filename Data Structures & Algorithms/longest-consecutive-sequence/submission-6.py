class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        hash_set = set(nums)
        hash_map = {num : False for num in nums}
        res, cnt = -1, 0
        for num in nums:
            c_cnt, c_num = 0, num       
            while(num in hash_set and not hash_map[num]):
                c_cnt += 1
                hash_map[num] = True
                num += 1
            
            if(c_cnt > cnt):
                res = c_num
                cnt = c_cnt
        
        return cnt
                
            





        