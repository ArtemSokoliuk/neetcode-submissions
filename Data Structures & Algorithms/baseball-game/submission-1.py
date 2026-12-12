class Solution:
    def calPoints(self, operations: List[str]) -> int:
        res = []
        final_sum = 0
        for op in operations:
            if op == "+":
                curr_sum = res[-1]+res[-2]
                res.append(curr_sum)
                final_sum+=curr_sum
            elif op == "C":
                final_sum-=res.pop()
            elif op == "D":
                curr_sum = res[-1]*2
                res.append(curr_sum)
                final_sum+=curr_sum
            else:
                curr_sum = int(op)
                res.append(curr_sum)
                final_sum+=curr_sum
        return final_sum