class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        charCount = defaultdict(list)
        for word in strs:
            characters = [0]*26
            for c in word:
                cValue = ord(c)-ord('a')
                characters[cValue]+=1
            charCount[tuple(characters)].append(word)
        return list(charCount.values())