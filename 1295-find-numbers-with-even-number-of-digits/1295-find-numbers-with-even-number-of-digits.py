class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        c = 0
        for i in nums:
            if len(str(i))%2==0:
                c+=1
            else:
                continue
        return c 