class Solution:
    def resultingString(self, s: str) -> str:
        l=list("abcdefghijklmnopqrstuvwxyz")
        ss=[]
        for i in s:
            if len(ss)==0:
                ss.append(i)
            else:
                x=l.index(ss[-1])
                y=l.index(i)
                if x==y+1 or y==x+1 or (x==0 and y==25) or (y==0 and x==25):
                    ss.pop()
                else:
                    ss.append(i)
        return "".join(ss)