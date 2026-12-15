class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0]*len(temperatures)
        stack = [] # pair: [temp, index]

        for index, t in enumerate(temperatures):
            while stack and t > stack[-1][0]:
                _, old_index = stack.pop()
                res[old_index] = index - old_index

            stack.append((t, index))
        
        return res


