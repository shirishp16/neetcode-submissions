class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        subsets, curSet = [], []
        nums.sort()

        def helper2(i, c):
            if i >= len(nums):
                subsets.append(c.copy())
            else:
                c.append(nums[i])
                helper2(i+1, c)
                c.pop()

                while i+1 < len(nums) and nums[i] == nums[i+1]:
                    i+=1

                helper2(i+1, c)

        helper2(0, curSet)
        return subsets
        