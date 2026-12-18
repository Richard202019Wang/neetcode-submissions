class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates = sorted(candidates)
        def backtrack(idx, subset):
            
            if sum(subset) == target:
                result.append(subset.copy())
                return
            
            if idx >= len(candidates) or sum(subset) > target:
                return
            
            for i in range(idx, len(candidates)):
                if i > idx and candidates[i] == candidates[i - 1]:
                    continue
                subset.append(candidates[i])
                if sum(subset) > target:
                    subset.pop()
                    break
                backtrack(i + 1, subset)
                subset.pop()
        
        backtrack(0, [])
        return result
        