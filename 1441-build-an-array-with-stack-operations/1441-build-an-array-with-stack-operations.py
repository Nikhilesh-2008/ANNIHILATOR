class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        res=[]
        c=0
        for i in range(1,n+1):
            res.append("Push")
            if i==target[c]:
                c+=1
            else:
                res.append("Pop")
            if c==len(target):
                break
        return res