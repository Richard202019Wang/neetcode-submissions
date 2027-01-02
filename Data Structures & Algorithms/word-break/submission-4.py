class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [(False, "")] * (len(s) + 1)
        dp[0] = (True, "")
        wordset = set(wordDict)
        for i in range(1, len(s) + 1):
            for word in wordset:
                if i >= len(word) and dp[i - len(word)][0] and word == s[i - len(word) : i]:
                    dp[i] = (True, dp[i - len(word)][1] + word)
                    break

        return dp[-1][0]
                    

                

        