class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix , suffix= [1], [1]
        i, j = 1, len(nums) - 2
        while(i < len(nums)):
            prefix.append(prefix[i-1]*nums[i-1])
            suffix.append(suffix[i-1]*nums[j+1])
            i += 1
            j -= 1
            
        i, j = 0, len(nums) - 1
        result = []
        while(i < len(nums)):
            result.append(prefix[i]*suffix[j])
            i += 1
            j -= 1
        
        return result
        


        

        