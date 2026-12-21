class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
        maxi = 0
        for i in range(len(number)):
            if number[i] == digit:
                cn = int(number[:i]+number[i+1:])
                if cn > maxi:
                    maxi = cn
        return str(maxi)
