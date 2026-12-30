import heapq
class MedianFinder:

    def __init__(self):
        self.small = []
        self.large = []
        
    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        if (abs(len(self.small) - len(self.large)) > 1):
            change = heapq.heappop(self.small)
            heapq.heappush(self.large, -change)
            
        if self.large and (-(self.small[0]) > self.large[0]):
            change = heapq.heappop(self.small)
            heapq.heappush(self.large, -change)
            if (abs(len(self.small) - len(self.large)) > 1):
                rem = heapq.heappop(self.large)
                heapq.heappush(self.small, -rem)
        
        # def helper():
            

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]
        return (-self.small[0] + self.large[0]) / 2
        
        