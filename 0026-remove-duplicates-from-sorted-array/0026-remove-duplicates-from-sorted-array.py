class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        l = len(nums)
        uni = sorted(list(set(nums)))
        for i in range(len(uni)):
            nums.remove(uni[i])
            nums.insert(i, uni[i])
        return len(uni)

            
                

            


