class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        if not temperatures: return []
        stack = [0]
        for i, t in enumerate(temperatures[1:], start =1):
            while stack and t > temperatures[stack[-1]]:
                index = stack.pop()
                result[index] = i-index 
            stack.append(i)

        return result