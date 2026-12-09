class Solution:
    def isValid(self, s: str) -> bool:
        matches = {'[':']','{':'}', '(':')'}
        brackets = []
        for c in s:
            if c in matches.keys():
                brackets.append(c)
            elif c in matches.values() and (not brackets or c != matches[brackets[-1]]):
                return False
            else:
                brackets.pop()
        return not brackets
