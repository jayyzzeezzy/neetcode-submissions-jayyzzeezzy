class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        l = 0
        for r in range(1, len(prices)):
            if prices[r] > prices[l]:
                p = prices[r] - prices[l]
                maxP = max(maxP, p)

            else: 
                l = r
        return maxP