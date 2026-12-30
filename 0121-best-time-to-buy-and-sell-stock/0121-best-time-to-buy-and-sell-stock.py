class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        memo = {}

        def recursion(index,canBuy):
            nonlocal prices

            if index >= len(prices):
                return 0
        
            if (index,canBuy) in memo:
                return memo[(index,canBuy)]
        
            if canBuy == True:      
                buy = recursion(index+1,False) - prices[index]
                skip = recursion(index+1,True)
                memo[(index,canBuy)] = max(buy, skip)
                return max(buy, skip)

            elif canBuy == False:   
                sell = prices[index]
                skip = recursion(index+1,False) 
                memo[(index,canBuy)] = max(sell, skip)
                return max(sell, skip)
                

        return recursion(0,True)

        
        



            
