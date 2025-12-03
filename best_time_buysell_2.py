class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        n = 0
        profit = 0
        length = len(prices)
        buy = False
        buy_price = 0

        while n < length - 1:
            
            if not buy and prices[n] < prices[n + 1]:
                buy = True
                buy_price = prices[n]

            
            elif buy and prices[n] > prices[n + 1]:
                profit += prices[n] - buy_price
                buy = False

            n += 1

        
        if buy:
            profit += prices[-1] - buy_price

        return profit
