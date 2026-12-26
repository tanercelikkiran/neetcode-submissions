class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        outer = 0
        l,r = outer+1, len(nums) - 1
        ans = []
        while nums[outer] <= 0 and outer < len(nums) - 2:
            while l < r:
                target = -1 * nums[outer]
                if nums[l] + nums[r] == target:
                    if [nums[outer], nums[l], nums[r]] not in ans:
                        ans.append([nums[outer], nums[l], nums[r]])
                    l += 1
                elif nums[l] + nums[r] < target:
                    l += 1
                else:
                    r -= 1
            outer += 1
            l,r = outer+1, len(nums) - 1
        return ans