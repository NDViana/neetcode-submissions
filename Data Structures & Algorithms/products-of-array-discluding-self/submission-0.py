class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        leftmost = [None]*n
        rightmost = [None]*n
        finalArr = [None]*n
        # populate leftmost array
        leftmost[0] = 1
        for i in range(1,n):
            leftmost[i] = nums[i-1]*leftmost[i-1]
        rightmost[-1] = 1
        for i in range(n-2,-1,-1):
            rightmost[i] = nums[i+1]*rightmost[i+1]
        for i in range(n):
            finalArr[i] = leftmost[i]*rightmost[i]
        return finalArr