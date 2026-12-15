class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        pc, cc = 0, 0
        for i in range(len(nums)-2):
            if nums[i] + nums[i+1] == nums[i+2]:
                cc+=1
            else:
                if pc < cc:
                    pc = cc
                    cc = 0
                else:
                    cc = 0
        return pc+2 if pc>=cc else cc+2

