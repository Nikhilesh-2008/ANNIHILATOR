class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        mor=[".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        s=set()
        for i in words:
            r=""
            for j in i:
                r+=mor[ord(j)-ord('a')]
            s.add(r)
        return len(s)