class Solution:
    def addDigits(self, num: int) -> int:
        def _sum(num):
            arr=[]
            while num>=1:
                arr.append(num%10)
                num=num//10
            return sum(arr)
        while num//10!=0:
            num=_sum(num)
        return num