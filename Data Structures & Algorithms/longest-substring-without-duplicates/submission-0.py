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

        """
            pwwkew
            L = 0
            best = 0

            while R in range len(s) | R at 0 
                while L in seen, so L is at P, and isn't seen 
                instead, add R, so that is also P? 
                and get the diff, that is 0
                then move 
                R at 1, w, add it, best is 1
                move R to 3
                oh.. we've seen r... 
                I changed while s[R] in seen:, remove s[L]
        """