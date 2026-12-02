class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
      temp=[]
      for num in nums:
        if num!=0:
            temp.append(num)
      while len(temp)<len(nums):
        temp.append(0)
      for i in range(len(nums)):
         nums[i]=temp[i]

    


        