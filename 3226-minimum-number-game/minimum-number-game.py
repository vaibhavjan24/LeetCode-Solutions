class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr=sorted(nums)
        for i in range(0,len(nums),2):
            temp=arr[i]
            arr[i]=arr[i+1]
            arr[i+1]=temp
        return arr