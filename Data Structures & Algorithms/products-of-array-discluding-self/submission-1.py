class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        finalArr = [1]*n
        # populate leftmost array
        prefix = 1
        for i in range(n):
            finalArr[i] = prefix
            prefix*=nums[i]
        postfix = 1
        for i in range(n-1,-1,-1):
            finalArr[i] *= postfix
            postfix *= nums[i]
        return finalArr