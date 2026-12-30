class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        dp_head, dp_last = [0] * len(nums), [0] * len(nums)
        dp_head[0] = nums[0]
        dp_head[1] = max(nums[0], nums[1])
        dp_last[1] = nums[1]
        # dp_last[2] = max(nums[1], nums[2])

        for i in range(2, len(nums) - 1):
            dp_head[i] = max(dp_head[i - 1], dp_head[i - 2] + nums[i])
        
        for i in range(2, len(nums)):
            dp_last[i] = max(dp_last[i - 1], dp_last[i - 2] + nums[i])
        
        return max(dp_last[-1], dp_head[len(nums) - 2])

        