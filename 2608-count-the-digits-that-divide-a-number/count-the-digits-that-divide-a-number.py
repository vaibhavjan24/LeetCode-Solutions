class Solution:
    def countDigits(self, num: int) -> int:
        def split(num):
            arr=[]
            while num>=1:
                arr.append(num%10)
                num=num//10
            return arr
        arr=split(num)
        count=0
        for i in range(len(arr)):
            if num%arr[i]==0:
                count=count+1
        return count