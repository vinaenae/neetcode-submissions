class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        minHeap = []
        d = dict(enumerate(queries))
        d = dict(sorted(d.items(), key=lambda x: x[1]))
        intervals.sort()
        output = []
        hashset = set()
        j = 0
        for key, value in d.items():
            while j < len(intervals) and intervals[j][0] <= value:
                tup = ((intervals[j][1] - intervals[j][0]) + 1, intervals[j][1])
                if tup not in hashset:
                    heapq.heappush(minHeap, tup)
                    hashset.add(tup)
                j += 1
            while minHeap and minHeap[0][1] < value:
                heapq.heappop(minHeap)
            if minHeap:
                d[key] = minHeap[0][0]
            else:
                d[key] = -1
        d = dict(sorted(d.items(), key=lambda x: x[0]))
        return list(d.values())
        
        

        