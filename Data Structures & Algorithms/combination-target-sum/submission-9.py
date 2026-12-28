class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def dfs(i, prev_sum, res):
            if prev_sum == target:
                result.append(res.copy())
                return
            
            if prev_sum > target or i >= len(nums):
                return
            
            # don't include
            temp = res.copy()
            dfs(i+1, prev_sum, res)
            if prev_sum + nums[i] <= target:
                temp.append(nums[i])
                dfs(i, prev_sum + nums[i], temp)
        
        dfs(0, 0, [])
        return result

            
        