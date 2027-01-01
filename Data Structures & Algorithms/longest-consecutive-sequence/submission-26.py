class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        v = set()
        longest = 1

        if len(nums) == 0:
            return 0

        for n in nums:
            v.add(n)

        for s in v:
            if s+1 not in v:
                i=1
                curr=1
                while s-i in v:
                    curr+=1
                    longest = max(longest, curr)
                    i+=1


        return longest

        
        



            


                









