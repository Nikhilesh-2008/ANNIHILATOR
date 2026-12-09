class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        ro=[]
        for i in matrix:
            ro.append(min(i))
        co=[]
        for i in range(len(matrix[0])):
            m=0
            for j in range(len(matrix)):
                m=max(m,matrix[j][i])
            co.append(m)
        luck=[]
        for i in ro:
            if i in co:
                luck.append(i)
        return luck