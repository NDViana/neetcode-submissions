class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        window = {}
        s1_map = {}

        for i in range(len(s1)):
            s1_map[s1[i]] = s1_map.get(s1[i], 0) +1
            window[s2[i]] = window.get(s2[i],0) + 1
        if window == s1_map: return True

        for i in range(len(s1), len(s2)):
            window[s2[i]] = window.get(s2[i], 0)+1
            window[s2[i-len(s1)]] -=1
            if window[s2[i-len(s1)]] == 0: del window[s2[i-len(s1)]]
            if window == s1_map: return True
        return False