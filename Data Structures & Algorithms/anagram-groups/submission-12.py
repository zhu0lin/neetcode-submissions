class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        dic = defaultdict(list)
        # {(freq array tuple): [anagrams]}

        for s in strs:
            freq = [0] * 26

            for char in s:
                freq[ord(char) - ord('a')] += 1

            dic[tuple(freq)].append(s)

        return list(dic.values())