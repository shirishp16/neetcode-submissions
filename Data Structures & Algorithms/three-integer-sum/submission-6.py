class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        seen = set()
        nums.sort()

        for i in range(len(nums)-2):
            l, r = i+1, len(nums)-1

            while l < r:
                if nums[l] + nums[i] + nums[r] == 0:
                    if (nums[l], nums[i], nums[r]) not in seen:
                        res.append([nums[l], nums[i], nums[r]])
                        seen.add((nums[l], nums[i], nums[r]))
                    l+=1
                    r-=1
                elif nums[l] + nums[i] + nums[r] < 0:
                    l+=1
                elif nums[l] + nums[i] + nums[r] > 0:
                    r-=1
        
        return res