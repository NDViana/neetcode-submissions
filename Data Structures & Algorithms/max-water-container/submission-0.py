class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0
        left, right = 0, len(heights)-1
        while left<right:
            max_water = max(min(heights[left],heights[right])*(right-left), max_water)
            if heights[left] > heights[right]:
                right-=1
            else:
                left+=1
        return max_water
