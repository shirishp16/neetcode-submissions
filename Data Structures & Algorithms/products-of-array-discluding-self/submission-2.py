class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        product = 1
        zeros = 0
        hasZero = False
        hasZeros = False

        for n in nums:
            if n != 0:
                product = product * n
            else:
                zeros += 1

        if zeros == 1:
            hasZero = True
        elif zeros > 1:
            hasZeros = True
        
        if hasZero == True:
            for n in nums:
                if n != 0:
                    result.append(0)
                else:
                    result.append(product)
        elif hasZeros == True:
            result = [0] * len(nums)
        else:
            for n in nums:
                result.append(product // n)
        

        return result


