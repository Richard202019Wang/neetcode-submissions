class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        result = []
        digit_map = {"2": ["a", "b", "c"],
        "3": ["d", "e", "f"],
        "4": ["g", "h", "i"],
        "5": ["j", "k", "l"],
        "6": ["m", "n", "o"],
        "7": ["p", "q", "r", "s"],
        "8": ["t", "u", "v"],
        "9": ["w", "x", "y", "z"]}

        def backtrack(i, path):
            if len(path) == len(digits):
                result.append(path)
                return
            
            for char in digit_map[digits[i]]:
                backtrack(i + 1, path + char)
        
        backtrack(0, "")
        return result
        
        
