class Solution:
    def canAliceWin(self, nums: List[int]) -> bool:
        def sumSingleDigit(nums):
            sum=0
            for num in nums:
                if num//10==0:
                    sum+=num
            return sum
        def sumDoubleDigit(nums):
            sum=0
            for num in nums:
                if num//10!=0 and num//100==0:
                    sum+=num
            return sum
        if sumSingleDigit(nums)>sum(nums)/2 or sumDoubleDigit(nums)>sum(nums)/2:
            return True
        else:
            return False