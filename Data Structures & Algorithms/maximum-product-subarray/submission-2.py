class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        result = nums[0]
        cur_min = nums[0]
        cur_max = nums[0]

        for i in range(1, len(nums)):
            selections = (nums[i], cur_min * nums[i], cur_max * nums[i])

            cur_min, cur_max = min(selections), max(selections)

            result = max(result, cur_max)
        
        return result
            

            
        