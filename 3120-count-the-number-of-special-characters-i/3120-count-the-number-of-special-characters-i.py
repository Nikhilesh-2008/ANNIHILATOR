class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
        l=[]
        u=[]
        for i in word:
            if i.islower() and i not in l:
                l.append(i)
            elif i.isupper() and i not in u:
                u.append(i)
        sc=0
        for i in l:
            if i.upper() in u:
                sc+=1
        return sc