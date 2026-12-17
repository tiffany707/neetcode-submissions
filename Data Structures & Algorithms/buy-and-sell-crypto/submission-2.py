class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        res = 0

        for n in prices:
            low = min(n, low)
            res = max(res, n - low)

        return res