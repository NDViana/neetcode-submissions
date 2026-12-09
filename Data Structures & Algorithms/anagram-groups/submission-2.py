class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dictionary = defaultdict(list)
        for l in strs:
            charArray = [0] * 26;
            for c in l:
                charArray[ord(c.lower())-ord('a'.lower())]+=1
            dictionary[tuple(charArray)].append(l);
        return dictionary.values();
            
        
            
        
        