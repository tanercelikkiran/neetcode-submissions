class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 0
        n = len(prices)
        ans = 0

        while r < n:
            ans = max(ans, prices[r]-prices[l])
            if prices[r] < prices[l]:
                l = r
                continue
            r +=1

        return ans

        