from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        d = deque()
        output = []
        for i in range(len(nums)):
        #     if not d:
        #         d.append(nums[i])
        #     elif nums[i] < d[-1]:
        #         d.append(nums[i])
        #         if len(d) == k:
        #             output.append(d.popleft())
        #     else:
        #         num_popped = 0
        #         while d and nums[i] > d[-1]:
        #             d.popleft()
        #             num_popped += 1
        #         if num_popped + 1 == k:
        #             output.append(nums[i])
        # return output
           while d and nums[d[-1]] < nums[i]:
            d.pop()
           
           d.append(i)

           if d[0] <= i - k:
             d.popleft()
        
           if i >= k - 1:
            output.append(nums[d[0]])
        return output
    