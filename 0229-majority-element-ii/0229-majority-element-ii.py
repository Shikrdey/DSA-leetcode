class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        thres = len(nums)/ 3
        res = []
        from collections import Counter
        count = Counter(nums)
        for key, value in count.items():
            if value > thres:
                res.append(key)
        return res