class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0
        maxprofit = 0
        for sell in range(1, len(prices)):
            currprofit = prices[sell] - prices[buy]
            maxprofit = max(currprofit, maxprofit)
            if currprofit < 0:
                buy = sell
        return maxprofit
        