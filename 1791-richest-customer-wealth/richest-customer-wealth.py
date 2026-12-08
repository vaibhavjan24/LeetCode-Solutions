class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        m=len(accounts)
        n=len(accounts[0])
        for i in range(m):
            sum=0
            for j in range(n):
                sum=sum+accounts[i][j]
            accounts[i][0]=sum
        biggest=0
        for k in range(m):
            if biggest<accounts[k][0]:
                biggest=accounts[k][0]
        return biggest
#class Solution:
#    def maximumWealth(self, accounts: list[list[int]]) -> int:
#        return max(sum(customer) for customer in accounts)
