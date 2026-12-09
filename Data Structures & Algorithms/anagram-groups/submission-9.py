class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        # loop through all strings
        for s in strs:
            alphabet = [0]*26
            # loop through all chars and change alphabet to that value
            for c in s:
                alphabet[ord(c.lower()) - ord('a')]+=1
            alphabetKey = tuple(alphabet)
            if alphabetKey not in anagrams:
                anagrams[alphabetKey] = [s]
            else:
                anagrams[alphabetKey].append(s)
        return list(anagrams.values())

