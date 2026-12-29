class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1] * len(nums)
        suf = [1] * len(nums)
        preProd = 1
        sufProd = 1
        output = [0] * len(nums)

        for i in range(1, len(nums)):
            preProd = preProd * nums[i-1]
            pre[i] = preProd
        
        for i in range(len(nums)-2, -1, -1):
            sufProd = sufProd * nums[i+1]
            suf[i] = sufProd

        for i in range(len(nums)):
            output[i] = suf[i] * pre[i]

        return output

        
        
        



        



