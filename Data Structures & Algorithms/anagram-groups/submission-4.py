class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = []
        characterValues = []
        index = 0
        for i,word in enumerate(strs):
            characters = 26*[0]
            for c in word:
                cValue = ord(c)-ord('a')
                characters[cValue]+=1
            if characters in characterValues:
                cIndex = characterValues.index(characters)
                words[cIndex].append(word)
            else:
                characterValues.append(characters)
                words.append([word])
        return words