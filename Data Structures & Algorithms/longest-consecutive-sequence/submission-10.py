class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hash_map = {num : False for num in nums}
        max_cnt, cnt = 0, 0
        
        for num in hash_map:
            ele = num - 1
            while(num in hash_map and not hash_map[num]):
                cnt += 1
                hash_map[num] = True
                num += 1

            while(ele in hash_map and not hash_map[ele]):
                cnt += 1
                hash_map[ele] = True
                ele -= 1

            max_cnt = max(cnt, max_cnt)
            cnt = 0
        
        return max_cnt
                
            





        