class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = []
        for i, h in enumerate(heights):
            index = i
            while stack and stack[-1][-1] > h:
                currI, currH = stack.pop()
                res = max(res, currH * (i - currI))
                index = currI
            stack.append([index, h])
        while stack:
            i, h = stack.pop()
            res = max(res, h * (len(heights) - i))
        return res
        
            
        