class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ('+','-','*','/')
        nums = []
        for t in tokens:
            if t in operators:
                if t == '+':
                    r = nums.pop()
                    l = nums.pop()
                    nums.append(l+r)
                elif t == '-':
                    r = nums.pop()
                    l = nums.pop()
                    nums.append(l-r)
                elif t == '*':
                    r = nums.pop()
                    l = nums.pop()
                    nums.append(l*r)
                else:
                    r = nums.pop()
                    l = nums.pop()
                    nums.append(int(l/r))

            else:
                nums.append(int(t))
        return nums[0]

