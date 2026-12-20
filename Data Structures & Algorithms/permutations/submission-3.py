class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        used = [False] * len(nums)
        def backtrack(cur):           
            if len(cur) == len(nums):
                result.append(cur.copy())
                return
            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                cur_num = nums[i]
                cur.append(cur_num)
                backtrack(cur)
                cur.pop()
                used[i] = False
        
        backtrack([])

        return result
        