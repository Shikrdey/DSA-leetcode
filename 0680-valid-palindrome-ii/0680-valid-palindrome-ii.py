class Solution:
    def validPalindrome(self, s: str) -> bool:
        def check(s, idx, l):
            for i in range(mid):
                if idx == -1:
                    if s[i] != s[l-i-1]:
                        return False
                else:
                    if s[i] != s[l-i-2]:
                        return False
            return True
        
        l, mid = len(s), len(s)//2
        cc, idx_f, idx_s = 0, -1, -1

        for i in range(mid):
            if s[i] != s[(l-i-1)]:
                idx_f = i
                idx_s = l-i-1
                break

        if idx_f != -1:
            s_f = s[:idx_f] + s[idx_f+1:]
            s_s = s[:idx_s] + s[idx_s+1:]
        else:
            return True

        fir = check(s_f, idx_f, l)
        sec = check(s_s, idx_s, l)
        if fir != sec:
            return True
        elif fir == True and sec == True:
            return True 
        else:
            return False






