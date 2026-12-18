class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res=list()
        nums.sort()
        # doing print output evaluation, saw that I missed the sort
        for i in range(len(nums)):
            if i != 0 and nums[i] == nums[i-1]: 
                    print(nums[i], nums[i-1])
                    continue
            j = i+1
            k = len(nums)-1
            while j < k:
                # had to shift the condition up above the while loop=
                # if we aren't at the start and the values are duplicates
                # skip them, otherwise, begin the evaluation and progress of j and k
                
                loopSum = nums[i]+nums[j]+nums[k]
                if loopSum > 0:
                    k-=1
                    continue
                elif loopSum < 0:
                    j+=1
                    continue
                    # question, what happens if we move just j? 
                    # k stays in the same place? that's fine right?
                    # if we keep k in the same spot but move j up, that should give us a fair check against the last k value, where we found the sum was too low. 
                    # but... 
                    # if we find a good value, move j and k together... 
                else: 
                    # this should mean that we found 0
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1
        return res