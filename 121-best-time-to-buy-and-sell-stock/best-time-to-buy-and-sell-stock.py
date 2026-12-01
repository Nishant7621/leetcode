class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left, right = 0, 1
        max_profit = 0
        
        while right < len(prices):
            # Agar profit ho raha hai (Buy < Sell)
            if prices[left] < prices[right]:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            else:
                # Agar right par price aur sasta hai, toh left ko wahan shift kar do!
                left = right
            right += 1
            
        return max_profit