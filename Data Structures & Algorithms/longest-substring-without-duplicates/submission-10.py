class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        w = set()
        longest, l = 0, 0

        for r in range(len(s)):
            if s[r] not in w:
                w.add(s[r])
                longest = max(longest, r-l+1)
            else:
                while s[l] != s[r]:
                    w.remove(s[l])
                    l += 1
                l+=1

        return longest
