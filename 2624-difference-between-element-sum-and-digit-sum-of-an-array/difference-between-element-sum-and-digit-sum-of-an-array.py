class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        def _sum(num):
            arr=[]
            while num>=1:
                arr.append(num%10)
                num=num//10
            return sum(arr)
        x=sum(nums)
        y=0
        for i in range((len(nums))):
            y=y+_sum(nums[i])
        return abs(x-y)