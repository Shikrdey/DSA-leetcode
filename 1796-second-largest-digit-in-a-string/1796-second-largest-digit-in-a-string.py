class Solution:
    def secondHighest(self, s: str) -> int:
        l = []
        for i in s:
            if i in '0123456789':
                if int(i) not in l:
                    l.append(int(i))
        l.sort()
        return l[-2] if len(l)>=2 else -1
