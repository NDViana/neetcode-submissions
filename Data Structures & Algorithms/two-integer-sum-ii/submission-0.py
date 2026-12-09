class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hMap = {}

        for i,n in enumerate(numbers):
            if target - n in hMap:
                return [hMap[target-n]+1,i+1]
            hMap[n] = i
        return []