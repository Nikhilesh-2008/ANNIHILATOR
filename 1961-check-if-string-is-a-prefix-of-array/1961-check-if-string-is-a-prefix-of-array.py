class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        w=""
        for i in words:
            w+=i
            if w==s:
                return True
            if len(w)>len(s):
                return False
        return False