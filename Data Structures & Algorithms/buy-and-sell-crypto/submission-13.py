class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = 0 # buy day, looking for lowest price
        sell = 1 # sell day, looking for highest price 
        max_profit = 0

        while sell < len(prices):
            if prices[sell] > prices[buy]:
                profit = prices[sell] - prices[buy]
                max_profit = max(max_profit, profit)
                sell += 1
            else:
                buy = sell
                sell += 1
        
        return max_profit 