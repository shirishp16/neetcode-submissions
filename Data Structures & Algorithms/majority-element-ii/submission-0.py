class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:

        freq = {}
        result = []

        for n in nums:
            if n in freq:
                freq[n] += 1
            else:
                freq[n] = 1

        for key, val in freq.items():
            if val > (len(nums) / 3):
                result.append(key)
        
        return result
                
        