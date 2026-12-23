class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not nums: return []
        indices = {}
        for i, num in enumerate(nums):
            if target-num in indices:
                return [indices[target-num],i]
            indices[num] = i
        return []