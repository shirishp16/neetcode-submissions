class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        sets = set()
        
        for n in nums:
            sets.add(n)
        
        found = False
        result = 1


        while found == False:
            if result in sets:
                result += 1
            else:
                found = True
        
        return result