class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = 0
        R = 1 
        bestReturn = 0
        while R < len(prices):
            print("L", L, "R", R, "prices", prices[L], prices[R])
            if prices[L] > prices[R]:
                L+=1
                continue
            if L == R: 
                R+=1
                continue

            bestReturn = max(bestReturn, prices[R]-prices[L])
            R+=1
                # if we have a valid pair to compare, check the math, and save the diff. only if R is greater than L. 
                # the other check L == R is a index check, don't let them be on the same spot. 
        return bestReturn

        """
            code trace to find a possible inf loop
            =10, 1, 5, 6, 7, 1=
            L 0, R 1
            10 and 1 
            L > R, L to 1, continue
            L 1, R 1, they are equal move R, R to 5 continue
            we don't hit the next if below
            L 1, R 5 --> L < R, max(0, 5-1) 4, right? save that
            I needed to move R, my debug fix.

            this failed now

            [5,1,5,6,7,1]

            L 5, R 1
            L and R at 1
            L 1, R 5
            now get the diff, 4
            move R, R at 6, diff is 5, replace bestReturn, 
            move R, R 7
            again L < R, diff is now 6, replace


        """