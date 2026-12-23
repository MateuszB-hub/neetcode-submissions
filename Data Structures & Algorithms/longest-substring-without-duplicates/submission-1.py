class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        L = 0
        best = 0

        for R in range(len(s)):
            while s[R] in seen:       # 1. the new letter
                seen.remove(s[L])     # 2. the letter at the left edge
                L+=1                  # 3. move the left edge
            seen.add(s[R])            # 4. let the new letter in
            best = max(best, R-L+1)     # 5. length from L to R, counting both ends

        return best