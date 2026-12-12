class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        xor = len(nums)

        for i in range(0, len(nums)):
            xor  ^=(i ^ nums[i])
        
        return xor