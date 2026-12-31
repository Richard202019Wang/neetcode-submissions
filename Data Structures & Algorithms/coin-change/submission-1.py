class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # dp = [[float("inf")] * len(coins) for _ in range(amount + 1)]
        # for i in range(len(coins)):
        #     dp[0][i] = 1

        # for i in range(1, amount + 1):
        #     for j in range(len(coins)):
        #         if i >= coins[j]:
        #             dp[i][j] = min(dp[i - coins[j]][j] + 1, dp[i][j - 1])

        # print(dp[-1])
        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            for j in range(len(coins)):
                if i >= coins[j]:
                    dp[i] = min(dp[i - coins[j]] + 1, dp[i])
                    
        return dp[-1] if dp[-1] != float("inf") else -1
        
        
        