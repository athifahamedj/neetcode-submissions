class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        buy = prices[0]

        for i in range(len(prices)) :

            buy = min(buy, prices[i])

            sell = prices[i] - buy

            max_profit = max(max_profit, sell)
            
        return max_profit

        