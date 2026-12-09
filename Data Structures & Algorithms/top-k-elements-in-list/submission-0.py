class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if not nums:
            return []
        count = {}
        # create empty list with nested sublist
        freq = [[] for _ in range(len(nums)+1)] 
        # keep count of numbers
        for i in nums:
            count[i] = 1+ count.get(i,0)
        for n,c in count.items():
            freq[c].append(n)
        ans = []
        for i in range(len(freq)-1, 0, -1):
            for n in freq[i]:
                ans.append(n)
                if len(ans) == k:
                    return ans
        return ans

        