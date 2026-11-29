class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        result = 0
        window = set()
        l = 0
        for r, char in enumerate(s):
            while char in window:
                window.remove(s[l])
                l += 1
            window.add(char)

            result = max(result, len(window))

        return result
        