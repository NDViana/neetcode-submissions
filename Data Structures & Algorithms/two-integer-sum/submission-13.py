class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for i,val  in enumerate(nums):
            required = target - val
            if required in seen:
                return [seen[required],i]
            seen[val] = i
