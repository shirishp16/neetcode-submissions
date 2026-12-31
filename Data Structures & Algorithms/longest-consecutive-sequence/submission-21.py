class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        numSet = set()
        longest = 1
        for n in nums:
            numSet.add(n)

        for n in numSet:
            if n+1 not in numSet:
                curr = i = 1
                while n-i in numSet:
                    curr+=1
                    longest = max(longest, curr)
                    i+=1

        return longest

        
        



            


                









