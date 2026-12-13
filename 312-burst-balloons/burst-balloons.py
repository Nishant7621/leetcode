class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        values = [1] + nums + [1]
        n = len(nums)

        # dp[left][right] is the best score from bursting
        # balloons strictly between left and right.
        dp = [[0] * (n + 2) for _ in range(n + 2)]

        # Process shorter sections before longer sections.
        for length in range(1, n + 1):
            for left in range(1, n - length + 2):
                right = left + length - 1

                # Try each balloon as the last one in this section.
                for last in range(left, right + 1):
                    coins = (
                        dp[left][last - 1]
                        + dp[last + 1][right]
                        + values[left - 1] * values[last] * values[right + 1]
                    )

                    dp[left][right] = max(dp[left][right], coins)

        return dp[1][n]