class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        characterCount = {}
        for c in s:
            characterCount[c] = characterCount.get(c,0)+1
        for c in t:
            characterCount[c] = characterCount.get(c,0)-1
        for key in characterCount.keys():
            if characterCount[key] != 0:
                return False
        return True