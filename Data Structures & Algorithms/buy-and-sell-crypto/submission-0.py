class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0
        left, right= 0,1
        profit_max=0
        while right<len(prices):
            if prices[left]<prices[right]:
                profit = prices[right]-prices[left]
                profit_max=max(profit_max, profit)
            else:
                left=right
            right+=1
        return profit_max


