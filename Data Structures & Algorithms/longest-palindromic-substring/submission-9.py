class Solution:
    def longestPalindrome(self, s: str) -> str:
        result = s[0]
        dp = [[False] * len(s) for _ in range(len(s))]

        for i in range(len(s) - 1, -1, -1):
            dp[i][i] = True
            for j in range(i + 1, len(s)):
                if j - i + 1 == 2 and s[i] == s[j]:
                    dp[i][j] = True
                    if 2 > len(result):
                        result = s[i : j + 1]

                elif dp[i + 1][j - 1] and s[i] == s[j]:
                    dp[i][j] = True
                    if j - i + 1 > len(result):
                        result = s[i : j + 1]
        return result

        