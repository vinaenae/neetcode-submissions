class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        adj = {i: [] for i in range(N)}

        for i in range(N):
            x1, y1 = points[i]
            for j in range(i+1, N):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                adj[i].append([dist, j])
                adj[j].append([dist, i])
        
        minHeap = [(0, 0)]
        visit = set()
        total_cost = 0
        def bfs(node):
            while minHeap:
                f, s = heapq.heappop(minHeap)
                if s in visit:
                    continue
                
                visit.add(s)
                nonlocal total_cost
                total_cost += f

                for cost, nei in adj[s]:
                    if nei not in visit:
                        heapq.heappush(minHeap, [cost, nei])
            return total_cost
        
        return bfs(0)



        

        