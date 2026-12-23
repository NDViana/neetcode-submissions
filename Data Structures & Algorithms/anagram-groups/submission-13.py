class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        words = {}
        for i,s in enumerate(strs):
            str_list = [0]*26
            for c in s:
                str_list[ord(c)-ord('a')]+=1
            str_key = tuple(str_list)
            if str_key in words:
                words[str_key].append(s)
            else:
                words[str_key] = [s]
        return list(words.values())