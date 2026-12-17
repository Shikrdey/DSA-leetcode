class Solution:
    def simplifyPath(self, path: str) -> str:
        l = path.split("/")
        res = []
        for i in range(len(l)):
            if ((l[i] != "") & (l[i] != ".")) & (l[i] !=".."):
                res.append(l[i])
            elif (l[i] == "..") & (len(res) !=0):
                res.pop()
        return "/"+"/".join(res)