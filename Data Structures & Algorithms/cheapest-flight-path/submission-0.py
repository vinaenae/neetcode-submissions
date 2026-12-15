class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = {i: float("inf") for i in range(n)}
        prices[src] = 0

        for i in range(k+1):
            tempCopy = prices.copy()
            for u, v, e in flights:
                if prices[u] == float("inf"):
                    continue
                cost = prices[u] + e
                if cost < tempCopy[v]:
                    tempCopy[v] = cost
            prices = tempCopy.copy()
        return prices[dst] if prices[dst] != float("inf") else -1

        