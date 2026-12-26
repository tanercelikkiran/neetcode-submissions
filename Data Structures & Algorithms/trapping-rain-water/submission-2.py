class Solution:
    def trap(self, height: List[int]) -> int:
        l, r  = 0, len(height) -1
        maxL, maxR = height[l], height[r]
        ans = 0
        while l < r:
            if maxL <= maxR:
                l +=1
                maxL = max(maxL, height[l])
                trapped = max((min(maxL, maxR) - height[l]), 0)
                ans += trapped
            else:
                r -=1
                maxR = max(maxR, height[r])
                trapped = max((min(maxL, maxR) - height[r]), 0)
                ans += trapped

        return ans

print(Solution().trap([4,2,0,3,2,5])) # 9