class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        a, b, c = points[0], points[1], points[2]
        x = a[0]*(b[1] - c[1])
        y = b[0]*(c[1] - a[1])
        z = c[0]*(a[1] - b[1])
        # (x_1(y_2 - y_3) + x_2(y_3 - y_1) + x_3(y_1 - y_2) = 0
        if points[0] != points[1] != points[2]:
            if x+y+z !=0:
                return True
            return False
        else:
            return False