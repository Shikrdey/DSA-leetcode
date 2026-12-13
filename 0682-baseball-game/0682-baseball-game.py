class Solution:
    def calPoints(self, operations: list[str]) -> int:
        rec = []
        for i in operations:
            if i not in "CD+":
                rec.append(int(i))
            elif i == "C":
                rec.pop()
            elif i == "D":
                rec.append(rec[-1] * 2)
            elif i == "+":
                rec.append(rec[-1] + rec[-2])
        return sum(rec)
