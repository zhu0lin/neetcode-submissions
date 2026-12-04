class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        res = nums[0]
        # l = 0
        runningSum = 0

        for r in range(len(nums)):
            
            if runningSum < 0:
                runningSum = 0
                
            runningSum += nums[r]
            res = max(res, runningSum)

        return res

            