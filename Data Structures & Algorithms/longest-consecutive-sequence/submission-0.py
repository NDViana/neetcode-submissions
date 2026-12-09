class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        numset = set(nums)
        maxCount = 0
        for n in numset:
            count = 1
            tempIterator = n
            if n-1 in numset: continue
            while tempIterator+1 in numset:
                count+=1
                tempIterator+=1
            maxCount = max(count,maxCount)
        return maxCount