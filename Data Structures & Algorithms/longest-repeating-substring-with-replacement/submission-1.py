class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = defaultdict(int)
        L = 0
        best = 0
        for R in range(len(s)):
            counts[s[R]]+=1
            while (R-L+1) - max(counts.values()) > k: 
                # if the greatest charcter count against the window doesn't have as much leftover space as k needs, get rid of the left side L 
                counts[s[L]]-=1
                L+=1
                #moving the window right + , not left - 
            # otherwise
            # save and check for the best window outcome 
            best = max(best, R-L+1) 

        return best