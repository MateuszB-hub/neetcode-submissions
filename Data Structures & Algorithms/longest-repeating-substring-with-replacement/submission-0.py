class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        L = 0
        counts = defaultdict(int) 
     
        bestRepeatingLen= 0
        for R in range(len(s)):
            counts[s[R]] += 1            
            while (R - L + 1) - max(counts.values()) > k:    
                    counts[s[L]]-=1
                    L+=1

            bestRepeatingLen = max(bestRepeatingLen, R - L +1)

        return bestRepeatingLen