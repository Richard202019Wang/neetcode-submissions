class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []

        def backtrack(idx, subset):
            if idx >= len(nums) or sum(subset) > target:
                return 
            if sum(subset) == target:
                result.append(subset.copy())
                return
            
            for i in range(idx, len(nums)):
                subset.append(nums[i])
                backtrack(i, subset)
                subset.pop()
            
        backtrack(0, [])
        return result

        