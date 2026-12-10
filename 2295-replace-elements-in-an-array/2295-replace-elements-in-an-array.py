class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]]=i
        for i in operations:
            o=i[0]
            n=i[1]
            id=d[o]
            nums[id]=n
            del d[o]
            d[n]=id
        return nums