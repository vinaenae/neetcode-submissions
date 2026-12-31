class Solution:
    def trap(self, height: List[int]) -> int:
        # left = 0
        # rain = 0
        # for i in range(left + 1, len(height) -1):
        #     if height[i] != 0:
        #         right = height[i]
        #         if height[left] < height[right]:
        #             rain += height[left]
        #             left += 1
        #         else:
        #             left = i
        #             continue
        l, r = 0, len(height) - 1
        maxL, maxR, mini = height[l], height[r], float("inf")
        total_rain = 0
        while l < r:
            if maxL <= maxR:
                l += 1
                curr_rain = maxL - height[l]
                maxL = height[l] if height[l] > maxL else maxL
            else:
                r -= 1
                curr_rain = maxR - height[r]
                maxR = height[r] if height[r] > maxR else maxR
            if curr_rain > 0:
                    total_rain += curr_rain
        return total_rain

