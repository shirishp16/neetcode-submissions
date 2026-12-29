class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        subsets, curSet, curSum = [], [], 0

        def helper(i, cSet, cSum):
            if i >= len(nums):
                return

            if cSum == target:
                subsets.append(cSet.copy())
                return
            elif cSum > target:
                return

            cSum += nums[i]
            cSet.append(nums[i])
            
            helper(i, cSet, cSum)
            cSet.pop()
            cSum -= nums[i]
            helper(i+1, cSet, cSum)   

        helper(0, curSet, curSum)

        return subsets