from typing import List
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        len1 = len(nums1)
        len2 = len(nums2)

        lenres = len1+len2

        num = [0] * 2001
        j = 0
        k = 0

        i = 0
        for i in range(lenres):
            if k < len2 and nums1[j] <= nums2[k]: 
                 num[i] = nums1[j]
                 j=j+1
            else:
                num[i] = nums1[k]
                k = k + 1


        #mid = len % 2 == 0 ? num[i] : (num[i-1] + num[i])/2


        print(i)
        if lenres%2 == 0:
            mid = (num[i] + num[i+1])/2
        else:
            mid = num[i+1]


        return mid
    

arr1= [1,3]
arr2=[2,4]

sol = Solution()
res = sol.findMedianSortedArrays(arr1,arr2)
