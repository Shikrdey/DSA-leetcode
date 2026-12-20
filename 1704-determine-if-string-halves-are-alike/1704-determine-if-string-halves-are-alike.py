class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        a, b = s[:len(s)//2], s[len(s)//2:]
        va, vb =0,0
        for i in a:
            if i.lower() in 'aeiou':
                va+=1
        for i in b:
            if i.lower() in 'aeiou':
                vb+=1
        if va==vb:
            return True
        else:
            return False
            