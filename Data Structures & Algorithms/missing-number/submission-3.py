class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = 1 << len(nums)
        for i in range(len(nums)-1, -1, -1):
            res = (res << i) >> nums[i]

        print('res', res)
        result = -1
        while res:
            res = res >> 1
            result += 1


        return result
