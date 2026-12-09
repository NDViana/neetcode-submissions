class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        counted = []
        maxlen = 0
        for i,c in enumerate(s):
            if c in counted:
                maxlen = max(maxlen,len(counted))
                counted = counted[counted.index(c)+1:]
            counted.append(c)
        return max(maxlen,len(counted))