class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tracked = set()
        for n in nums:
            tracked.add(n)
        return len(nums) != len(tracked)