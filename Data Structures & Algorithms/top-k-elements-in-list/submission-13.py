class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        freq = Counter(nums)
        # {1:1, 2:2, 3:3}

        res = []

        freq_arr = [[] for _ in range(len(nums) + 1)]
        # [[], [], []. []]

        for num in freq:
            freq_arr[freq[num]].append(num)
            # print(freq_arr)
        # [[], [1], [2], [3]]

        for i in range(len(freq_arr) - 1, -1 , -1):

            for num in freq_arr[i]:
                res.append(num)
                
                if len(res) == k:
                    return res
