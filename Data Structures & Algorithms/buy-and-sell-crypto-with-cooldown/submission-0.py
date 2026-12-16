class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # def dfs(status, index):
        #     if index == len(prices) - 1:
        #         return node + prices[index]
        #     if status == True:
        #         return dfs(price, index, i + 1)
        #     if status == False:
        #     prices[index]

                
        #     # Returns price
        #     if (index, status) in memo:
        #         return memo[(index, status)]
            
        #     memo[(index, status)] = max(dfs(price, i+1), dfs(price i+2))
        memo = {}
        def dfs(i, buying):
            if i >= len(prices):
                return 0
            if (i, buying) in memo:
                return memo[(i, buying)]
            cooling = dfs(i+1, buying)
            if buying:
                buy = dfs(i+1, False) - prices[i]
                memo[(i, buying)] = max(buy, cooling)
            else:
                sell = dfs(i+2, True) + prices[i]
                memo[(i, buying)] = max(sell, cooling)
            return memo[(i, buying)]
        return dfs(0, True)   