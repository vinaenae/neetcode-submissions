class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        stack = []
        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                maxArea = max(maxArea, height * (i - idx))
                start = idx
            stack.append((start, h))
        
        for i, h in stack:
            maxArea = max(maxArea, h * (len(heights) - i))
        return maxArea


        #     if i - 1 >= 0 and heights[i] < heights[i - 1] and stack:
        #         while stack:
        #             idx, hei = stack.pop()
        #             curr_min = min(hei, heights[i])
        #             maxArea = max(maxArea, ((i - idx) + 1) * (curr_min))    
        #     else:
        #         maxArea = max(maxArea, heights[i])
        #         print(maxArea)                
        #     stack.append((i, heights[i]))
        # return maxArea


        
        