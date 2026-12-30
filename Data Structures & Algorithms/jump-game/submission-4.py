class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0
        i = 0
         
        while i < len(nums):
            farthest = max(farthest, i + nums[i])

            if i == len(nums) - 1:
                return True

            if i == farthest and nums[i] == 0:
                return False
            
            i+=1

        return False

        

