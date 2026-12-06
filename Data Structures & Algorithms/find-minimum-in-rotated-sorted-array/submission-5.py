class Solution:
    def findMin(self, nums: List[int]) -> int:
        i, j = 0, len(nums)-1
        res = nums[0]
        while(i < j):
            mid = (i + j) // 2
            if(nums[j] <= nums[i]):
                res = min(res, nums[j])
                if(nums[mid] <= nums[j]):
                    j = mid
                else:
                    i = mid + 1
            else:
                res = min(res, nums[i])
                break
        
        return res