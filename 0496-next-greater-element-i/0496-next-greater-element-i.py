class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        result=[]

        for i in nums1:
            found=False
            for j in nums2:
                if i==j:
                    found=True
                elif found and j>i:
                    result.append(j)
                    break
            else:
                result.append(-1)
        return result

        