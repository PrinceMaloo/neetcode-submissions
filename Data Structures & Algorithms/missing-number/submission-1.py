class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        max_val = 1
        for i in range(1, len(nums)+1):
            max_val *= i
        flag =  False
        print("max", max_val)
        for num in nums:
            if num== 0:
                flag = True
                continue
            max_val = max_val // num
            
        return max_val if flag == True else 0