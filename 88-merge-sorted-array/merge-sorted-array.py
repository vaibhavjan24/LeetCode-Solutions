class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        i=0
        j=0
        arr=[]
        while i<m and j<n:
            if nums1[i]<nums2[j]:
                arr.append(nums1[i])
                i=i+1
            elif nums1[i]>nums2[j]:
                arr.append(nums2[j])
                j=j+1
            else:
                arr.append(nums1[i])
                arr.append(nums2[j])
                i=i+1
                j=j+1
        if i==m:
            for k in range(j,n,1):
                arr.append(nums2[k])
        if j==n:
            for k in range(i,m,1):
                arr.append(nums1[k])                
        for i in range(len(arr)):
            nums1[i]=arr[i]
        return nums1