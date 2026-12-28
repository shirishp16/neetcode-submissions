class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        subsets, c = [], []


        def helper(i, curSet):

            if i >= len(nums):
                subsets.append(curSet.copy())
            else:
                curSet.append(nums[i])
                helper(i+1, curSet)
                curSet.pop()
                helper(i+1, curSet)


        helper(0, c)

        return subsets

        