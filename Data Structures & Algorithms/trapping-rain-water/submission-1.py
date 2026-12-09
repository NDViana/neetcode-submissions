class Solution:
    def trap(self, height: List[int]) -> int:
        count, left, right = 0, 0, len(height)-1
        maxLeft, maxRight = height[left], height[right]
        if len(height) < 3: return 0
        
        while left < right:
            if maxLeft < maxRight:
                left+=1
                maxLeft = max(maxLeft, height[left])
                count += maxLeft - height[left]
            else:
                right -= 1
                maxRight = max(maxRight, height[right])
                count += maxRight - height[right]
        return count