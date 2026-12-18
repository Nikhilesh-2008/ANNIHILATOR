class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        c={}
        l=0
        bl=0
        for i in range(len(fruits)):
            rf=fruits[i]
            if rf in c:
                c[rf]+=1
            else:
                c[rf]=1
            while len(c)>2:
                lf=fruits[l]
                c[lf]-=1
                if c[lf]==0:
                    del c[lf]
                l+=1
            length=i-l+1
            bl=max(bl,length)
        return bl