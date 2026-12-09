class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        min_start = float('inf')
        for i, p in enumerate(prices):
            min_start = min(min_start,p)
            max_profit = max(max_profit,p - min_start)
        return max_profit
            