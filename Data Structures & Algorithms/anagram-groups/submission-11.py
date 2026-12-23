class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        words = {}
        for i,s in enumerate(strs):
            str_key = tuple(sorted(s))
            if str_key in words:
                words[str_key].append(s)
            else:
                words[str_key] = [s]
        return list(words.values())