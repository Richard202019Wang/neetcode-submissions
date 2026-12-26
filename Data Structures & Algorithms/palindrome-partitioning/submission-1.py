class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        def ispalindrome(word):
            l, r = 0, len(word) - 1
            while l < r:
                if word[l] != word[r]:
                    return False
                l += 1
                r -= 1
            return True
    
        def backtrack(i, path):
            if "".join(path) == s:
                result.append(path.copy())
                return
            if i >= len(s):
                return
            
            for idx in range(i, len(s)):
                sub = s[i :idx + 1]
                if ispalindrome(sub):
                    path.append(sub)
                    backtrack(idx + 1, path)
                    path.pop()
        
        backtrack(0, [])
        return result
            


        