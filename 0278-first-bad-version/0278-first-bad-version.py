# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low, hi= 0, n
        while low < hi:
            med = (low+hi)//2
            if isBadVersion(med):
                hi = med
            else:
                low = med + 1
        return low
