class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [0] * len(nums)
        preProd = 1
        sufProd = 1

        for i in range(len(nums)):
            output[i] = preProd
            preProd *= nums[i]
        
        for i in range(len(nums)-1, -1, -1):
            output[i] *= sufProd
            sufProd *= nums[i]

        return output

        
        
        



        



