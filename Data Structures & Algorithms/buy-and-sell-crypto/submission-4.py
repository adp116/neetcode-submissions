class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        output = 0

        while r < len(prices):
            if prices[l]<prices[r]:
                output = max((prices[r]-prices[l]),output)
            else:
                l = r
            r += 1
        return output
        