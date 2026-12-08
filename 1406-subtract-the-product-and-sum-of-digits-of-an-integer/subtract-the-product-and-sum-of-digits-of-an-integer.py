class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        def _sum(n):
            sum=0
            while n//10!=0:
                sum=sum+n%10
                n=n//10
            return sum+n
        def _multiply(n):
            product=1
            while n//10!=0:
                product=product*(n%10)
                n=n//10
            return n*product
        return _multiply(n)-_sum(n)