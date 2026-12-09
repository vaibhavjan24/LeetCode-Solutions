class Solution:
    def calPoints(self, operations: list[str]) -> int:
        # arr=[]
        # for i in range(len(operations)):
        #     if operations[i]=='+':
        #         arr[i]=arr[i-1]=arr[i-2]
        #     elif operations[i]=='D':
        #         arr[i]=2*arr[i-1]
        #     elif operations[i]=='C':
        #         del arr[i-1]
        #     else:
        #         arr.append(operations[i])

        rec=[]
        for op in operations:
            if op=='+':
                rec.append(rec[-1]+rec[-2])
            elif op=='D':
                rec.append(rec[-1]*2)
            elif op=='C':
                del(rec[-1])
            else:
                rec.append(int(op))
        return sum(rec)