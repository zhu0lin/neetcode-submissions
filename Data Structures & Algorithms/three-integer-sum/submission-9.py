class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        # [-4, -1, -1, 0, 1, 2]
    

        res = []

        for i in range(len(sorted_nums) - 2):

            if i > 0 and sorted_nums[i] == sorted_nums[i - 1]:
                continue

            l = i + 1
            r = len(sorted_nums) - 1

            while l < r:
                if sorted_nums[i] + sorted_nums[l] + sorted_nums[r] == 0:
                    res.append([sorted_nums[i], sorted_nums[l], sorted_nums[r]])
                    l += 1
                    r -= 1

                    while l < r and sorted_nums[l - 1] == sorted_nums[l]: 
                        l += 1

                    while l < r and sorted_nums[r] == sorted_nums[r + 1]:
                        r -= 1

                elif sorted_nums[i] + sorted_nums[l] + sorted_nums[r] < 0:
                    l += 1

                else:
                    r -= 1

                
            

        return res