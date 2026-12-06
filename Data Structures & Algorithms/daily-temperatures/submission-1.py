class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for idx, t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                _, i = stack.pop()
                result[i] = idx - i
            stack.append((t, idx))
        
        return result

        