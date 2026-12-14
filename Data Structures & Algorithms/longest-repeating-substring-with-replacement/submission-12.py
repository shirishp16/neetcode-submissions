class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        freq = {}
        l = 0
        longest = 0
        length = 0
        most = 0

        for r in range(len(s)):
            if s[r] not in freq:
                freq[s[r]] = 1
            else:
                freq[s[r]] += 1
            length += 1
            most = max(most, freq[s[r]])

            if (length - most) > k:
                freq[s[l]] -= 1
                l += 1
                length -= 1

            longest = max(length, freq[s[r]])
        
        return longest