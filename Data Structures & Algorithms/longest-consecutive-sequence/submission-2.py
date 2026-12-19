class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_streak = 0
        numSet = set(nums)
        for num in nums:
            currentRun = 0
            if num-1 in numSet:
                continue
            else: 
                current_num = num
                current_streak = 1
                while current_num + 1 in numSet:
                    current_num += 1
                    current_streak += 1

            max_streak = max(max_streak, current_streak)
        return max_streak 
                