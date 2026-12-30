class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        if len(nums) == 2:
            return max(nums[1], nums[0])
        if len(nums) == 3:
            return max(nums[0]+nums[2], nums[1])

        dp = [nums[0], nums[1], nums[0]+nums[2]]

        i = 3
        most = nums[0]+nums[2]
        while i < len(nums):
            curr = nums[i] + max(dp[i-2], dp[i-3])
            most = max(curr, most)
            dp.append(curr)

            i+=1

        return most
        