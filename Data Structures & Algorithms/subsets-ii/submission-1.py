class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        def backtrack(idx, path):
            result.append(path.copy())

            if idx > len(nums):
                return
            
            for i in range(idx, len(nums)):
                # continue on the same nums[i] with previous one on the same level
                if i > idx and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()
            
        backtrack(0, [])

        return result