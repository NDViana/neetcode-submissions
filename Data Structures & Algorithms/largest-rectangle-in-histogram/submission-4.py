class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        count = 0
        rec = [] # index val pair
        for i, h in enumerate(heights):
            start = i
            while rec and h < rec[-1][1]:
                index, height = rec.pop()
                count = max(count, (i-index)*height)
                start = index
            rec.append((start,h))
        hlen = len(heights)
        for p in rec:
            count = max(count, (hlen- p[0])*p[1])
        return count