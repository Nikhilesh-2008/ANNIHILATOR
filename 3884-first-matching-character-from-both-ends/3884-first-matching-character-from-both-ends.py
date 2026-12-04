class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        l=list(s)
        le,r=0,len(l)-1
        while le<=r:
            if l[le]==l[r]:
                return le
            else:
                le+=1
                r-=1
        else:
            return -1