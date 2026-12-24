class Solution:
    def findLHS(self, nums: list[int]) -> int:
        count={}
        for i in nums:
            count[i]=count.get(i,0)+1
        result=0
        for i in count:
            if i+1 in count:
                result=max(result,count[i]+count[i+1])
        return result
    