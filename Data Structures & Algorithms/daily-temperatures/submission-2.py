class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        res = [0] * len(temperatures)
        

        for i , j in enumerate(temperatures):
            while stack and j > stack[-1][0]:
                sVal,sInd = stack.pop()
                res[sInd] = i - sInd
            stack.append((j,i))
        return res
        