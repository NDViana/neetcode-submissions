class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        counted = {}
        maxlen = 0
        lastIndex =0
        for i,c in enumerate(s):
            if c in counted and counted[c] >= lastIndex:
                maxlen = max(maxlen,i-lastIndex)
                lastIndex = counted[c]+1
            counted[c] = i
        return max(maxlen,len(s)-lastIndex)